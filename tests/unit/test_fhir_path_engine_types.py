from fhircraft.fhir.path.collection import FHIRPathCollection
from collections import namedtuple
from decimal import Decimal as PythonDecimal

import pytest

from fhircraft.fhir.path.engine.core import (
    Element,
    This,
    FHIRPathCollectionItem,
    TypeSpecifier,
)
from fhircraft.fhir.path.engine.literals import Date, Quantity
from fhircraft.fhir.path.engine.types import Is, As, LegacyIs, LegacyAs, Type
from fhircraft.fhir.path.type_structures import ClassInfo, SimpleTypeInfo
from fhircraft.fhir.path import parse_fhirpath
from fhircraft.exceptions import FHIRPathEvaluationError
from fhircraft.fhir.resources.datatypes.R4.primitive import (
    String as FHIRString,
    Integer as FHIRInteger,
    Boolean as FHIRBoolean,
    Decimal as FHIRDecimal,
    Date as FHIRDate,
    DateTime as FHIRDateTime,
    Time as FHIRTime,
    Instant as FHIRInstant,
    Uri as FHIRUri,
    Canonical as FHIRCanonical,
    PositiveInt as FHIRPositiveInt,
    UnsignedInt as FHIRUnsignedInt,
)
from fhircraft.fhir.resources.datatypes.R4.core.practitioner import Practitioner
from fhircraft.fhir.resources.datatypes.R4.complex import Narrative
from fhircraft.fhir.path.environment import FHIRPathEnvironment

env = FHIRPathEnvironment.from_environmental(fhirRelease="R4")

# -------------
# Is
# -------------

test_cases = (
    # FHIR String type checking
    ("ABC", "FHIR.string", True),
    ("123", "FHIR.string", True),
    ("", "FHIR.string", True),
    (123, "FHIR.string", False),
    # FHIR Integer type checking
    (12, "FHIR.integer", True),
    (-12, "FHIR.integer", True),
    (0, "FHIR.integer", True),
    ("12", "FHIR.integer", False),
    ("-12", "FHIR.integer", False),
    (True, "FHIR.integer", False),
    (12.0, "FHIR.integer", False),
    # FHIR UnsignedInt type checking
    (12, "FHIR.unsignedInt", True),
    ("12", "FHIR.unsignedInt", False),
    (0, "FHIR.unsignedInt", True),
    (-12, "FHIR.unsignedInt", False),
    ("-12", "FHIR.unsignedInt", False),
    # FHIR PositiveInt type checking
    (12, "FHIR.positiveInt", True),
    ("12", "FHIR.positiveInt", False),
    (0, "FHIR.positiveInt", False),
    (-12, "FHIR.positiveInt", False),
    ("-12", "FHIR.positiveInt", False),
    # System Integer type checking
    (12, "System.Integer", True),
    ("12", "System.Integer", False),
    (0, "System.Integer", True),
    (-12, "System.Integer", True),
    ("-12", "System.Integer", False),
    # FHIR Decimal type checking
    (23, "FHIR.decimal", False),
    (23.32, "FHIR.decimal", True),
    (PythonDecimal("23.32"), "FHIR.decimal", True),
    ("23.32", "FHIR.decimal", False),
    ("23", "FHIR.decimal", False),
    (True, "FHIR.decimal", False),
    # System Decimal type checking
    (23, "System.Decimal", False),
    (23.32, "System.Decimal", True),
    ("23.32", "System.Decimal", False),
    ("23", "System.Decimal", False),
    # FHIR Boolean type checking
    (True, "FHIR.boolean", True),
    ("true", "FHIR.boolean", False),
    (False, "FHIR.boolean", True),
    ("false", "FHIR.boolean", False),
    (1, "FHIR.boolean", False),
    ("invalid", "FHIR.boolean", False),
    # System Boolean type checking
    (True, "System.Boolean", True),
    ("true", "System.Boolean", False),
    (False, "System.Boolean", True),
    ("false", "System.Boolean", False),
    ("invalid", "System.Boolean", False),
    # FHIR Complex type checking
    (Date("@2024"), "FHIR.date", True),
    (Quantity(12, "g"), "FHIR.Quantity", True),
    (
        Practitioner(gender="example"),
        "FHIR.Practitioner",
        True,
    ),
    # System Complex type checking
    (Date("@2024"), "System.Date", True),
    (Quantity(12, "g"), "System.Quantity", True),
    (
        Practitioner(gender="example"),
        "System.Quantity",
        False,
    ),
    # FHIR primitive class instances — type checking via is/as
    (FHIRString(value="ABC"), "FHIR.string", True),
    (FHIRInteger(value=12), "FHIR.integer", True),
    (FHIRBoolean(value=True), "FHIR.boolean", True),
    (FHIRDecimal(value=23.32), "FHIR.decimal", True),
    (FHIRDate(value="2024-01-01"), "FHIR.date", True),
    (FHIRDateTime(value="2024-01-01T10:30:00"), "FHIR.dateTime", True),
    (FHIRTime(value="10:30:00"), "FHIR.time", True),
    (FHIRInstant(value="2024-01-15T10:30:00Z"), "FHIR.instant", True),
    (FHIRUri(value="http://example.com"), "FHIR.uri", True),
    (
        FHIRCanonical(value="http://hl7.org/fhir/ValueSet/example"),
        "FHIR.canonical",
        True,
    ),
    (FHIRPositiveInt(value=5), "FHIR.positiveInt", True),
    (FHIRUnsignedInt(value=5), "FHIR.unsignedInt", True),
    # Cross-type checks — primitive instance against wrong type specifier
    (FHIRString(value="ABC"), "FHIR.integer", False),
    (FHIRInteger(value=12), "FHIR.string", False),
    (FHIRDateTime(value="2024-01-01T10:30:00Z"), "FHIR.canonical", False),
    (FHIRString(value="http://example.com"), "FHIR.uri", False),
    (FHIRCanonical(value="http://example.com"), "FHIR.uri", True),
    (FHIRPositiveInt(value=5), "FHIR.integer", True),
)


@pytest.mark.filterwarnings("ignore:.*dom-6.*")
@pytest.mark.parametrize("left, type_specifier, expected", test_cases)
def test_is_returns_correct_boolean(left, type_specifier, expected):
    resource = namedtuple("Resource", ["left"])(left=left)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Is(Element("left"), TypeSpecifier(type_specifier)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result[0] == expected


def test_is_returns_empty_for_empty_collection():
    result = Is(Element("left"), TypeSpecifier("string")).evaluate(
        FHIRPathCollection([]), env
    )
    assert result == []


def test_is_string_representation():
    expression = Is(Element("field"), TypeSpecifier("string"))
    assert str(expression) == "field is string"


@pytest.mark.filterwarnings("ignore:.*dom-6.*")
@pytest.mark.parametrize("left, type_specifier, expected", test_cases)
def test_legacy_is_returns_correct_boolean(left, type_specifier, expected):
    collection = [FHIRPathCollectionItem(value=left)]
    result = LegacyIs(TypeSpecifier(type_specifier)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result[0] == expected


def test_legacy_is_returns_empty_for_empty_collection():
    result = LegacyIs(TypeSpecifier("string")).evaluate(FHIRPathCollection([]), env)
    assert result == []


@pytest.mark.parametrize(
    "expression, expected",
    [
        (LegacyIs(TypeSpecifier("System.Integer")), [True]),
        (LegacyAs(TypeSpecifier("System.Integer")), [42]),
    ],
)
def test_legacy_type_functions_use_input_not_enclosing_context(expression, expected):
    result = expression.evaluate(
        FHIRPathCollection([42]), env.with_context("outer", 0)
    )
    assert result == expected


@pytest.mark.parametrize(
    "value, type_specifier, expected",
    [
        (1, "Integer", True),
        ("1", "Integer", False),
        (True, "Integer", False),
        (1.0, "Decimal", True),
        (1, "Decimal", False),
        ("1", "Decimal", False),
        ("1.0", "Decimal", False),
        (True, "Decimal", False),
        (1, "String", False),
    ],
)
def test_legacy_is__does_not_coerce_values_to_unqualified_types(
    value, type_specifier, expected
):
    result = LegacyIs(TypeSpecifier(type_specifier)).evaluate(
        FHIRPathCollection([value]), env
    )
    assert result == [expected]


def test_legacy_is_string_representation():
    expression = LegacyIs(TypeSpecifier("string"))
    assert str(expression) == "is(string)"


# -------------
# As
# -------------


@pytest.mark.filterwarnings("ignore:.*dom-6.*")
@pytest.mark.parametrize("expected, type_specifier, equal", test_cases)
def test_as_returns_correct_boolean(expected, type_specifier, equal):
    collection = [FHIRPathCollectionItem(value=expected)]
    result = As(This(), TypeSpecifier(type_specifier)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result[0] == expected if equal else result == []


def test_as_returns_empty_for_empty_collection():
    result = As(This(), TypeSpecifier("string")).evaluate(FHIRPathCollection([]), env)
    assert result == []


def test_as_string_representation():
    expression = As(Element("field"), TypeSpecifier("string"))
    assert str(expression) == "field as string"


@pytest.mark.filterwarnings("ignore:.*dom-6.*")
@pytest.mark.parametrize("expected, type_specifier, equal", test_cases)
def test_legacy_as_returns_correct_boolean(expected, type_specifier, equal):
    collection = [FHIRPathCollectionItem(value=expected)]
    result = LegacyAs(TypeSpecifier(type_specifier)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result[0] == expected if equal else result == []


def test_legacy_as_returns_empty_for_empty_collection():
    result = LegacyAs(TypeSpecifier("string")).evaluate(FHIRPathCollection([]), env)
    assert result == []


def test_legacy_as_string_representation():
    expression = LegacyAs(TypeSpecifier("string"))
    assert str(expression) == "as(string)"


@pytest.fixture
def raw_patient():
    return {"resourceType": "Patient", "active": True, "gender": "male"}


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("Patient.active.is(boolean)", True),
        ("Patient.active.is(Boolean)", False),
        ("Patient.active.is(System.Boolean)", False),
        ("Patient.gender.is(code)", True),
        ("Patient.gender.is(string)", True),
        ("Patient.is(Patient)", True),
        ("Patient.is(DomainResource)", True),
        ("Patient.is(System.Patient)", False),
    ],
)
def test_legacy_is__uses_declared_types_of_raw_values(raw_patient, expression, expected):
    assert parse_fhirpath(expression)._evaluate_wrapped(raw_patient, env) == [expected]


def test_legacy_as__keeps_the_location_of_its_input(raw_patient):
    result = parse_fhirpath("Patient.active.as(boolean)")._evaluate_wrapped(
        raw_patient, env
    )
    assert [item.canonical_path for item in result._items] == ["Patient.active"]


@pytest.mark.parametrize(
    "expression",
    [
        "Patient.gender.as(string1)",
        "Patient.gender.ofType(string1)",
        "Patient.gender.is(string1)",
        "Patient.gender is string1",
        "Patient.gender as string1",
    ],
)
def test_type_functions__raise_fhirpath_error_for_unknown_types(
    raw_patient, expression
):
    with pytest.raises(FHIRPathEvaluationError, match="string1"):
        parse_fhirpath(expression)._evaluate_wrapped(raw_patient, env)


# -------------
# Type
# -------------


@pytest.mark.parametrize(
    "value, expected",
    [
        (1, SimpleTypeInfo(namespace="System", name="Integer", baseType="System.Any")),
        ("1", SimpleTypeInfo(namespace="System", name="String", baseType="System.Any")),
        (True, SimpleTypeInfo(namespace="System", name="Boolean", baseType="System.Any")),
        (
            PythonDecimal("1.5"),
            SimpleTypeInfo(namespace="System", name="Decimal", baseType="System.Any"),
        ),
        (
            Date("@2024"),
            SimpleTypeInfo(namespace="System", name="Date", baseType="System.Any"),
        ),
        (
            Quantity(12, "g"),
            SimpleTypeInfo(namespace="System", name="Quantity", baseType="System.Any"),
        ),
        (
            FHIRBoolean(value=True),
            SimpleTypeInfo(namespace="FHIR", name="boolean", baseType="FHIR.Element"),
        ),
        (
            FHIRPositiveInt(value=1),
            SimpleTypeInfo(namespace="FHIR", name="positiveInt", baseType="FHIR.integer"),
        ),
        (
            Narrative(status="generated", div='<div xmlns="http://www.w3.org/1999/xhtml">x</div>'),
            ClassInfo(namespace="FHIR", name="Narrative", baseType="FHIR.Element"),
        ),
        (
            Practitioner(active=True),
            ClassInfo(namespace="FHIR", name="Practitioner", baseType="FHIR.DomainResource"),
        ),
    ],
)
@pytest.mark.filterwarnings("ignore:.*dom-6.*")
def test_type_evaluate__returns_type_info_of_values(value, expected):
    assert Type().evaluate(FHIRPathCollection([value]), env) == [expected]


def test_type_evaluate__returns_type_info_of_each_item():
    result = Type().evaluate(FHIRPathCollection(["a", 1]), env)
    assert [info.name for info in result] == ["String", "Integer"]


def test_type_evaluate__returns_empty_for_empty_collection():
    assert Type().evaluate(FHIRPathCollection([]), env) == []


def test_type_evaluate__skips_values_of_unknown_type():
    assert Type().evaluate(FHIRPathCollection([object()]), env) == []


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("Patient.type().name", "Patient"),
        ("Patient.type().namespace", "FHIR"),
        ("Patient.type().baseType", "FHIR.DomainResource"),
        ("Patient.active.type().name", "boolean"),
        ("Patient.active.type().namespace", "FHIR"),
        ("Patient.gender.type().name", "code"),
        ("Patient.gender.type().baseType", "FHIR.string"),
        ("Patient.ofType(Patient).type().name", "Patient"),
        ("Patient.active.ofType(boolean).type().name", "boolean"),
    ],
)
def test_type_evaluate__uses_declared_types_of_raw_values(raw_patient, expression, expected):
    assert parse_fhirpath(expression)._evaluate_wrapped(raw_patient, env) == [expected]


def test_type_string_representation():
    assert str(Type()) == "type()"
