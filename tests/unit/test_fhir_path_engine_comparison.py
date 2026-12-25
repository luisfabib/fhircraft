from fhircraft.fhir.path.collection import FHIRPathCollection
import pytest
from collections import namedtuple
from datetime import date, datetime
from decimal import Decimal as PythonDecimal
from operator import gt, lt, le, ge

from fhircraft.exceptions import FHIRPathTypeError
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.resources.datatypes.R4.complex import Quantity, Duration
from fhircraft.fhir.resources.datatypes.R4.primitive import (
    String as FHIRString,
    Integer as FHIRInteger,
    Decimal as FHIRDecimal,
)

from fhircraft.fhir.path.engine.literals import (
    Date as FHIRPathDate,
    DateTime as FHIRPathDateTime,
    Decimal as FHIRPathDecimal,
    Integer as FHIRPathInteger,
    Long as FHIRPathLong,
    Quantity as FHIRPathQuantity,
    Time as FHIRPathTime,
)
from fhircraft.fhir.path.engine.comparison import *
from fhircraft.fhir.path.engine.additional import GetValue
from fhircraft.fhir.path.engine.core import (
    Element,
    EmptyCollection,
    FHIRPathCollectionItem,
    Invocation,
    Literal,
)

env = FHIRPathEnvironment.empty()


@pytest.mark.parametrize(
    "comparison, compare",
    [(GreaterThan, gt), (LessThan, lt), (LessEqualThan, le), (GreaterEqualThan, ge)],
)
@pytest.mark.parametrize(
    "left, right, left_value, right_value",
    [
        (FHIRPathInteger(1), FHIRPathDecimal(2), 1, 2),
        (FHIRPathDecimal(1), FHIRPathInteger(2), 1, 2),
        (FHIRPathLong(1), FHIRPathInteger(2), 1, 2),
        (FHIRPathInteger(1), FHIRPathLong(2), 1, 2),
        (1, 2.0, 1, 2),
        (1.0, 2, 1, 2),
        (FHIRInteger(value=1), FHIRDecimal(value=2), 1, 2),
        (FHIRDecimal(value=1), FHIRInteger(value=2), 1, 2),
        (
            Quantity(value=1, code="1", system="http://unitsofmeasure.org"),
            FHIRPathInteger(2),
            1,
            2,
        ),
        (FHIRPathQuantity(1, "1"), 2, 1, 2),
        (1, FHIRPathQuantity(2, "1"), 1, 2),
        (date(2024, 1, 1), FHIRPathDateTime("@2024-01-02T"), 1, 2),
        (FHIRPathDateTime("@2024-01-01T"), date(2024, 1, 2), 1, 2),
        (datetime(2024, 1, 1), datetime(2024, 1, 2), 1, 2),
        ("2024-01-01", FHIRPathDate("@2024-01-02"), 1, 2),
        (FHIRPathDate("@2024-01-01"), FHIRString(value="2024-01-02"), 1, 2),
        ("2024-01-01T10:00", FHIRPathDateTime("@2024-01-01T11:00"), 1, 2),
        (FHIRPathDateTime("@2024-01-01T10:00"), "2024-01-01T11:00", 1, 2),
        ("10:00", FHIRPathTime("@T11:00"), 1, 2),
        (FHIRPathTime("@T10:00"), "11:00", 1, 2),
    ],
)
def test_comparison_implicitly_converts_to_common_type(
    comparison, compare, left, right, left_value, right_value
):
    collection = FHIRPathCollection(
        [namedtuple("Resource", ["left", "right"])(left, right)]
    )
    result = comparison(Element("left"), Element("right")).evaluate(collection, env)
    assert result == [compare(left_value, right_value)]


@pytest.mark.parametrize(
    "comparison", [GreaterThan, LessThan, LessEqualThan, GreaterEqualThan]
)
@pytest.mark.parametrize(
    "left,right",
    [
        (True, 1), (1, True), (True, False), ("1", 1), (1, "1"),
        (object(), 1), ("2024-02-30", FHIRPathDate("@2024-03-01")),
    ],
)
def test_comparison_rejects_incompatible_types(comparison, left, right):
    collection = FHIRPathCollection(
        [namedtuple("Resource", ["left", "right"])(left, right)]
    )
    with pytest.raises(FHIRPathTypeError):
        comparison(Element("left"), Element("right")).evaluate(collection, env)


@pytest.mark.parametrize(
    "comparison, expected", [(GreaterThan, True), (LessThan, False)]
)
def test_comparison__decimal_beyond_decimal_range_is_compared(comparison, expected):
    result = comparison(
        Literal(PythonDecimal("1E+999999999")), Literal(1)
    ).evaluate(FHIRPathCollection(), env)
    assert result == [expected]


@pytest.mark.parametrize(
    "comparison", [GreaterThan, LessThan, LessEqualThan, GreaterEqualThan]
)
def test_comparison__infinite_quantity_amount_in_other_units_returns_empty_collection(
    comparison,
):
    left = FHIRPathQuantity(float("inf"), "kg")
    result = comparison(Literal(left), Literal(FHIRPathQuantity(1, "g"))).evaluate(
        FHIRPathCollection(), env
    )
    assert result == FHIRPathCollection()


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("1 < 2.0", True),
        ("2.0 > 1", True),
        ("1L <= 2", True),
        ("2 >= 1L", True),
        ("1 < 2 '1'", True),
        ("'2024-01-01' < @2024-01-02", True),
        ("@T11:00 > '10:00'", True),
        ("'2024-1' > '2024-02'", True),
    ],
)
def test_parsed_comparison_converts_operands(expression, expected):
    from fhircraft.fhir.path.parser import FHIRPathParser

    assert FHIRPathParser().parse(expression).evaluate(FHIRPathCollection(), env) == [
        expected
    ]


@pytest.mark.parametrize("operator", ["<", ">", "<=", ">="])
@pytest.mark.parametrize(
    "left, right",
    [
        ("@2018-03", "@2018-03-01"),
        ("@2018-03-01T10:30", "@2018-03-01T10:30:00"),
        ("@T10:30", "@T10:30:00"),
    ],
)
def test_comparison_with_different_temporal_precision_returns_empty_collection(
    operator, left, right
):
    from fhircraft.fhir.path.parser import FHIRPathParser

    expression = FHIRPathParser().parse(f"{left} {operator} {right}")
    assert expression.evaluate(FHIRPathCollection(), env) == []


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("@2012 < @2013-01", True),
        ("@2012-02 > @2012-01-31", True),
        ("@2012-01-01T10:30 < @2012-01-02", True),
        ("@2012-01-01T10:30 >= @2012-01-01T10:29:59", True),
        ("@T10:30 > @T10:29:59", True),
        ("@T10 < @T11:15", True),
        ("@2018-03-01T10:30:00 = @2018-03-01T10:30:00.000", True),
        ("@2018-03-01T10:30:00 <= @2018-03-01T10:30:00.000", True),
    ],
)
def test_comparison__different_temporal_precision_decided_by_a_shared_component(
    expression, expected
):
    from fhircraft.fhir.path.parser import FHIRPathParser

    assert FHIRPathParser().parse(expression).evaluate(FHIRPathCollection(), env) == [
        expected
    ]


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("@2017-11-05T01:30:00.0-04:00 < @2017-11-05T01:15:00.0-05:00", True),
        ("@2017-11-05T01:30:00.0-04:00 > @2017-11-05T01:15:00.0-05:00", False),
        ("@1974-12-25T14:35:45-05:00 < @1975-01-01T00:00:00Z", True),
        ("@2012-12-31T23:30-02:00 > @2013-01-01T01:00Z", True),
        ("@2012-12-31T23:30-02:00 < @2013 ", True),
    ],
)
def test_comparison__datetimes_with_timezones_compared_in_utc(expression, expected):
    from fhircraft.fhir.path.parser import FHIRPathParser

    assert FHIRPathParser().parse(expression).evaluate(FHIRPathCollection(), env) == [
        expected
    ]


def test_comparison__times_with_timezones_compared_in_utc():
    # Time literals cannot have a timezone offset, but Time values (e.g. from toTime()) can
    left, right = FHIRPathTime("@T23:30-02:00"), FHIRPathTime("@T01:00Z")
    assert LessThan(Literal(left), Literal(right)).evaluate(
        FHIRPathCollection(), env
    ) == [False]


def test_comparison__timezone_on_one_side_only_returns_empty_collection():
    from fhircraft.fhir.path.parser import FHIRPathParser

    expression = "@2012-01-01T10:30 < @2012-01-01T11:30Z"
    assert FHIRPathParser().parse(expression).evaluate(FHIRPathCollection(), env) == []


def test_comparison__time_timezone_on_one_side_only_returns_empty_collection():
    left, right = FHIRPathTime("@T10:30"), FHIRPathTime("@T11:30Z")
    assert LessThan(Literal(left), Literal(right)).evaluate(
        FHIRPathCollection(), env
    ) == []


def test_comparison__date_and_datetime_compared_by_shared_components():
    collection = FHIRPathCollection(
        [
            namedtuple("Resource", ["left", "right"])(
                FHIRPathDateTime("@2026-12-23T10:00:00Z"), FHIRPathDate("@1974-12-25")
            )
        ]
    )
    result = GreaterThan(Element("left"), Element("right")).evaluate(collection, env)
    assert result == [True]


@pytest.mark.parametrize(
    "comparison, expected",
    [(GreaterThan, False), (LessThan, True), (LessEqualThan, True), (GreaterEqualThan, False)],
)
@pytest.mark.parametrize(
    "left",
    [
        Quantity(value=1, unit="mg/dL"),
        {"value": 1, "unit": "mg/dL"},
    ],
)
@pytest.mark.parametrize(
    "right",
    [
        Quantity(value=2, unit="mg/dL"),
        Quantity(value=2, unit="mg/dL", code="mg/dL", system="http://unitsofmeasure.org"),
        {"value": 2, "unit": "mg/dL", "code": "mg/dL", "system": "http://unitsofmeasure.org"},
    ],
)
def test_comparison__quantity_unit_text_compares_with_the_same_unit(
    comparison, expected, left, right
):
    collection = FHIRPathCollection(
        [namedtuple("Resource", ["left", "right"])(left, right)]
    )
    result = comparison(Element("left"), Element("right")).evaluate(collection, env)
    assert result == [expected]


@pytest.mark.parametrize(
    "comparison", [GreaterThan, LessThan, LessEqualThan, GreaterEqualThan]
)
@pytest.mark.parametrize(
    "left, right",
    [
        (Quantity(value=1, unit="tablets"), Quantity(value=2)),
        (Quantity(value=1), Quantity(value=2, unit="tablets")),
        (Quantity(value=1, unit="mg"), Quantity(value=2, code="g", system="http://unitsofmeasure.org")),
        (Quantity(value=1, unit="tablets"), FHIRPathInteger(2)),
    ],
)
def test_comparison__quantity_unit_text_with_another_unit_returns_empty_collection(
    comparison, left, right
):
    collection = FHIRPathCollection(
        [namedtuple("Resource", ["left", "right"])(left, right)]
    )
    assert comparison(Element("left"), Element("right")).evaluate(collection, env) == []


@pytest.mark.parametrize(
    "comparison", [GreaterThan, LessThan, LessEqualThan, GreaterEqualThan]
)
@pytest.mark.parametrize(
    "left, right",
    [
        (FHIRPathQuantity(1, "year"), FHIRPathQuantity(1, "a")),
        (FHIRPathQuantity(1, "mo"), FHIRPathQuantity(1, "month")),
    ],
)
def test_comparison__calendar_and_ucum_durations_above_weeks_return_empty_collection(
    comparison, left, right
):
    assert comparison(Literal(left), Literal(right)).evaluate(FHIRPathCollection(), env) == []


def test_comparison__quantities_without_unit_compare_by_value():
    collection = FHIRPathCollection(
        [namedtuple("Resource", ["left", "right"])(Quantity(value=1), Quantity(value=2))]
    )
    assert LessThan(Element("left"), Element("right")).evaluate(collection, env) == [True]


# -------------
# GreaterThan
# -------------

greater_than_cases = (
    (0, 1, False),
    (1, 0, True),
    (10, 5, True),
    (10, 5.0, True),
    ("abc", "ABC", True),
    (
        Quantity(value=12, code="m", system="http://unitsofmeasure.org"),
        Quantity(value=4, code="m", system="http://unitsofmeasure.org"),
        True,
    ),
    (
        Quantity(value=12, code="m", system="http://unitsofmeasure.org"),
        Quantity(value=120, code="cm", system="http://unitsofmeasure.org"),
        True,
    ),
    (
        Duration(value=12, code="s", system="http://unitsofmeasure.org"),
        Duration(value=4, code="s", system="http://unitsofmeasure.org"),
        True,
    ),
    (
        Duration(value=12, code="min", system="http://unitsofmeasure.org"),
        Duration(value=120, code="s", system="http://unitsofmeasure.org"),
        True,
    ),
    (FHIRPathQuantity(12, "m"), FHIRPathQuantity(4, "m"), True),
    (
        FHIRPathQuantity(4, "m"),
        FHIRPathQuantity(120, "cm"),
        True,
    ),
    ("@2018-03-01", "@2018-01-01", True),
    ("@2018-03", "@2018-03-01", False),
    ("@2018-03-01T10:30:00", "@2018-03-01T10:00:00", True),
    ("@2018-03-01T10", "@2018-03-01T10:30", False),
    ("@T10:30:00", "@T10:00:00", True),
    ("@T10", "@T10:30", False),
    ("@T10:30:00", "@T10:30:00.0", False),
    # FHIR primitive class instances
    (FHIRString(value="abc"), FHIRString(value="ABC"), True),
    (FHIRInteger(value=10), FHIRInteger(value=5), True),
    (FHIRDecimal(value=10.5), FHIRDecimal(value=5.0), True),
    (FHIRInteger(value=5), FHIRInteger(value=10), False),
)


@pytest.mark.parametrize("left, right, expected", greater_than_cases)
def test_greaterthan__returns_correct_boolean(left, right, expected):
    collection = FHIRPathCollection()
    result = GreaterThan(
        Literal(left),
        Literal(right),
    ).evaluate(FHIRPathCollection(collection), env)
    assert result == [expected]


@pytest.mark.parametrize(
    "left, right",
    (
        (None, 1),
        (1, None),
        (None, None),
    ),
)
def test_greaterthan__an_empty_operand_returns_empty_collection(left, right):
    collection = FHIRPathCollection()
    left = Literal(left) if left is not None else EmptyCollection()
    right = Literal(right) if right is not None else EmptyCollection()
    result = GreaterThan(left, right).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_greaterthan__comparison_between_incompatible_units_returns_empty_collection():
    collection = FHIRPathCollection()
    left = FHIRPathQuantity(1, "mg")
    right = FHIRPathQuantity(1, "h")
    result = GreaterThan(Literal(left), Literal(right)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == []


def test_greaterthan__string_representation():
    expression = GreaterThan(Element("left"), Element("right"))
    assert str(expression) == "left > right"


# -------------
# LessThan
# -------------


less_than_cases = (
    (0, 1, True),
    (1, 0, False),
    (10, 5, False),
    (10, 5.0, False),
    ("abc", "ABC", False),
    (
        Quantity(value=12, code="m", system="http://unitsofmeasure.org"),
        Quantity(value=4, code="m", system="http://unitsofmeasure.org"),
        False,
    ),
    (
        Quantity(value=12, code="m", system="http://unitsofmeasure.org"),
        Quantity(value=120, code="cm", system="http://unitsofmeasure.org"),
        False,
    ),
    (
        Duration(value=12, code="s", system="http://unitsofmeasure.org"),
        Duration(value=4, code="s", system="http://unitsofmeasure.org"),
        False,
    ),
    (
        Duration(value=12, code="min", system="http://unitsofmeasure.org"),
        Duration(value=120, code="s", system="http://unitsofmeasure.org"),
        False,
    ),
    (FHIRPathQuantity(12, "m"), FHIRPathQuantity(4, "m"), False),
    (
        FHIRPathQuantity(4, "m"),
        FHIRPathQuantity(120, "cm"),
        False,
    ),
    ("@2018-03-01", "@2018-01-01", False),
    ("@2018-03-01T10:30:00", "@2018-03-01T10:00:00", False),
    ("@2018-03-01T10", "@2018-03-01T10:30", True),
    ("@T10:30:00", "@T10:00:00", False),
    ("@T10", "@T10:30", True),
    # FHIR primitive class instances
    (FHIRString(value="ABC"), FHIRString(value="abc"), True),
    (FHIRInteger(value=5), FHIRInteger(value=10), True),
    (FHIRDecimal(value=2.5), FHIRDecimal(value=5.0), True),
    (FHIRInteger(value=10), FHIRInteger(value=5), False),
)


@pytest.mark.parametrize("left, right, expected", less_than_cases)
def test_lessthan_returns_correct_boolean(left, right, expected):
    resource = namedtuple("Resource", ["left", "right"])(left=left, right=right)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = LessThan(
        Element("left"),
        Element("right"),
    ).evaluate(FHIRPathCollection(collection), env)
    assert result == [expected]


@pytest.mark.parametrize(
    "left, right",
    (
        (None, 1),
        (1, None),
        (None, None),
    ),
)
def test_lessthan__an_empty_operand_returns_empty_collection(left, right):
    collection = FHIRPathCollection()
    left = Literal(left) if left is not None else EmptyCollection()
    right = Literal(right) if right is not None else EmptyCollection()
    result = LessThan(left, right).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_lessthan__comparison_between_incompatible_units_returns_empty_collection():
    collection = FHIRPathCollection()
    left = FHIRPathQuantity(1, "mg")
    right = FHIRPathQuantity(1, "h")
    result = LessThan(Literal(left), Literal(right)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == []


def test_lessthan__string_representation():
    expression = LessThan(Element("left"), Element("right"))
    assert str(expression) == "left < right"


# ----------------
# LessEqualThan
# ----------------

less_equal_than_cases = (
    (0, 1, True),
    (1, 0, False),
    (10, 5, False),
    (2.5, 5.0, True),
    ("abc", "ABC", False),
    (
        Quantity(value=12, code="m", system="http://unitsofmeasure.org"),
        Quantity(value=4, code="m", system="http://unitsofmeasure.org"),
        False,
    ),
    (
        Quantity(value=1, code="m", system="http://unitsofmeasure.org"),
        Quantity(value=1, code="m", system="http://unitsofmeasure.org"),
        True,
    ),
    (
        Quantity(value=12, code="m", system="http://unitsofmeasure.org"),
        Quantity(value=120, code="cm", system="http://unitsofmeasure.org"),
        False,
    ),
    (
        Quantity(value=1, code="m", system="http://unitsofmeasure.org"),
        Quantity(value=100, code="cm", system="http://unitsofmeasure.org"),
        True,
    ),
    (
        Duration(value=12, code="s", system="http://unitsofmeasure.org"),
        Duration(value=4, code="s", system="http://unitsofmeasure.org"),
        False,
    ),
    (
        Duration(value=1, code="s", system="http://unitsofmeasure.org"),
        Duration(value=1, code="s", system="http://unitsofmeasure.org"),
        True,
    ),
    (
        Duration(value=12, code="min", system="http://unitsofmeasure.org"),
        Duration(value=120, code="s", system="http://unitsofmeasure.org"),
        False,
    ),
    (
        Duration(value=1, code="min", system="http://unitsofmeasure.org"),
        Duration(value=60, code="s", system="http://unitsofmeasure.org"),
        True,
    ),
    (FHIRPathQuantity(12, "m"), FHIRPathQuantity(4, "m"), False),
    (FHIRPathQuantity(1, "m"), FHIRPathQuantity(1, "m"), True),
    (
        FHIRPathQuantity(4, "m"),
        FHIRPathQuantity(120, "cm"),
        False,
    ),
    (
        FHIRPathQuantity(1, "m"),
        FHIRPathQuantity(100, "cm"),
        True,
    ),
    ("@2018-03-01", "@2018-01-01", False),
    ("@2018-03-01T10:30:00", "@2018-03-01T10:00:00", False),
    ("@2018-03-01T10:30:00", "@2018-03-01T10:30:00.0", True),
    ("@T10:30:00", "@T10:00:00", False),
    ("@T10:30:00", "@T10:30:00.0", True),
    # FHIR primitive class instances
    (FHIRString(value="ABC"), FHIRString(value="abc"), True),
    (FHIRString(value="abc"), FHIRString(value="abc"), True),
    (FHIRInteger(value=5), FHIRInteger(value=10), True),
    (FHIRInteger(value=5), FHIRInteger(value=5), True),
    (FHIRDecimal(value=2.5), FHIRDecimal(value=5.0), True),
    (FHIRDecimal(value=5.0), FHIRDecimal(value=5.0), True),
)


@pytest.mark.parametrize("left, right, expected", less_equal_than_cases)
def test_lessequalthan__returns_correct_boolean(left, right, expected):
    resource = namedtuple("Resource", ["left", "right"])(left=left, right=right)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = LessEqualThan(
        Element("left"),
        Element("right"),
    ).evaluate(FHIRPathCollection(collection), env)
    assert result == [expected]


@pytest.mark.parametrize(
    "left, right",
    (
        (None, 1),
        (1, None),
        (None, None),
    ),
)
def test_lessequalthan__an_empty_operand_returns_empty_collection(left, right):
    collection = FHIRPathCollection()
    left = Literal(left) if left is not None else EmptyCollection()
    right = Literal(right) if right is not None else EmptyCollection()
    result = LessEqualThan(left, right).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_lessequalthan__comparison_between_incompatible_units_returns_empty_collection():
    collection = FHIRPathCollection()
    left = FHIRPathQuantity(1, "mg")
    right = FHIRPathQuantity(1, "h")
    result = LessEqualThan(Literal(left), Literal(right)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == []


def test_lessequalthan__string_representation():
    expression = LessEqualThan(Element("left"), Element("right"))
    assert str(expression) == "left <= right"


# ----------------
# GreaterEqualThan
# ----------------

greater_equal_than_cases = (
    (0, 1, False),
    (1, 0, True),
    (10, 5, True),
    (2.5, 5.0, False),
    ("abc", "ABC", True),
    (
        Quantity(value=12, code="m", system="http://unitsofmeasure.org"),
        Quantity(value=4, code="m", system="http://unitsofmeasure.org"),
        True,
    ),
    (
        Quantity(value=1, code="m", system="http://unitsofmeasure.org"),
        Quantity(value=1, code="m", system="http://unitsofmeasure.org"),
        True,
    ),
    (
        Quantity(value=12, code="m", system="http://unitsofmeasure.org"),
        Quantity(value=120, code="cm", system="http://unitsofmeasure.org"),
        True,
    ),
    (
        Quantity(value=1, code="m", system="http://unitsofmeasure.org"),
        Quantity(value=100, code="cm", system="http://unitsofmeasure.org"),
        True,
    ),
    (
        Duration(value=12, code="s", system="http://unitsofmeasure.org"),
        Duration(value=4, code="s", system="http://unitsofmeasure.org"),
        True,
    ),
    (
        Duration(value=1, code="s", system="http://unitsofmeasure.org"),
        Duration(value=1, code="s", system="http://unitsofmeasure.org"),
        True,
    ),
    (
        Duration(value=12, code="min", system="http://unitsofmeasure.org"),
        Duration(value=120, code="s", system="http://unitsofmeasure.org"),
        True,
    ),
    (
        Duration(value=1, code="min", system="http://unitsofmeasure.org"),
        Duration(value=60, code="s", system="http://unitsofmeasure.org"),
        True,
    ),
    (FHIRPathQuantity(12, "m"), FHIRPathQuantity(4, "m"), True),
    (FHIRPathQuantity(1, "m"), FHIRPathQuantity(1, "m"), True),
    (
        FHIRPathQuantity(4, "m"),
        FHIRPathQuantity(120, "cm"),
        True,
    ),
    (
        FHIRPathQuantity(1, "m"),
        FHIRPathQuantity(100, "cm"),
        True,
    ),
    ("@2018-03-01", "@2018-01-01", True),
    ("@2018-03-01T10:30:00", "@2018-03-01T10:00:00", True),
    ("@T10:30:00", "@T10:00:00", True),
    # FHIR primitive class instances
    (FHIRString(value="abc"), FHIRString(value="ABC"), True),
    (FHIRString(value="abc"), FHIRString(value="abc"), True),
    (FHIRInteger(value=10), FHIRInteger(value=5), True),
    (FHIRInteger(value=5), FHIRInteger(value=5), True),
    (FHIRDecimal(value=10.5), FHIRDecimal(value=5.0), True),
    (FHIRDecimal(value=5.0), FHIRDecimal(value=5.0), True),
)


@pytest.mark.parametrize("left, right, expected", greater_equal_than_cases)
def test_greaterequalthan__returns_correct_boolean(left, right, expected):
    resource = namedtuple("Resource", ["left", "right"])(left=left, right=right)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = GreaterEqualThan(
        Element("left"),
        Element("right"),
    ).evaluate(FHIRPathCollection(collection), env)
    assert result == [expected]


@pytest.mark.parametrize(
    "left, right",
    (
        (None, 1),
        (1, None),
        (None, None),
    ),
)
def test_greaterequalthan__an_empty_operand_returns_empty_collection(left, right):
    collection = FHIRPathCollection()
    left = Literal(left) if left is not None else EmptyCollection()
    right = Literal(right) if right is not None else EmptyCollection()
    result = GreaterEqualThan(left, right).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_greaterequalthan__comparison_between_incompatible_units_returns_empty_collection():
    collection = FHIRPathCollection()
    left = FHIRPathQuantity(1, "mg")
    right = FHIRPathQuantity(1, "h")
    result = GreaterEqualThan(Literal(left), Literal(right)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == []


def test_greaterequalthan__string_representation():
    expression = GreaterEqualThan(Element("left"), Element("right"))
    assert str(expression) == "left >= right"
