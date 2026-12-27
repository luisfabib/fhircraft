"""The utility module contains the object representations of the utility FHIRPath functions."""

from abc import ABC
from typing import Literal as TypingLiteral
from calendar import monthrange
import datetime
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal as PythonDecimal, localcontext
from dataclasses import dataclass, fields
import logging
import math
from typing import NamedTuple, Optional, Callable

from fhircraft.exceptions import (
    FHIRPathEvaluationError,
    FHIRPathException,
    FHIRPathRuntimeError,
    FHIRPathTypeError,
)
from fhircraft.fhir.path.accessors import ElementAccessor, RootAccessor, _root_label
from fhircraft.fhir.path.engine.core import (
    FHIRPathNode,
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathFunction,
    Literal,
)
from fhircraft.fhir.path.engine.filtering import Select
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.utils import ensure_list
import fhircraft.fhir.path.engine.literals as System

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("FHIRPath")

__all__ = [
    "Trace",
    "Now",
    "TimeOfDay",
    "Today",
    "DefineVariable",
    "LowBoundary",
    "HighBoundary",
    "Precision",
    "Pathname",
    "YearOf",
    "MonthOf",
    "DayOf",
    "HourOf",
    "MinuteOf",
    "SecondOf",
    "MillisecondOf",
    "TimezoneOffsetOf",
    "DateOf",
    "TimeOf",
]


def _last_day_of_month(filled: dict[str, int]) -> int:
    return monthrange(filled["year"], filled["month"])[1]


Direction = TypingLiteral["low", "high"]


class _Component(NamedTuple):
    """A temporal component (month, day, hour, ...) that may be missing."""

    attr: str
    digits: int  # cumulative digits needed for this component to be "in precision"
    low: int
    high: int | Callable[[dict[str, int]], int]  # callable if it depends on other parts

    def default(self, direction: Direction, filled: dict[str, int]) -> int:
        bound = self.low if direction == "low" else self.high
        return bound(filled) if callable(bound) else bound


class _SecondSpec(NamedTuple):
    int_digits: int  # cumulative digits up to whole seconds
    frac_digits: int  # cumulative digits up to fractional seconds


@dataclass(frozen=True)
class _TemporalSpec:
    full_digits: int  # maximum precision supported by the type
    base_attr: str  # always-present, most significant component
    base_digits: int
    components: tuple[_Component, ...] = ()
    seconds: _SecondSpec | None = None


_DATE_COMPONENTS = (
    _Component("month", 6, 1, 12),
    _Component("day", 8, 1, _last_day_of_month),
)


class Trace(FHIRPathFunction):
    """
    A representation of the FHIRPath [`trace()`](http://hl7.org/fhirpath/N1/#tracename-string-projection-expression-collection) function.

    Attributes:
        name  (str | FHIRPathNode): Subtring query or FHIRPath to evaluate for the trace name.
        projection (FHIRPathNode, optional): The projection expression to evaluate for the trace.
    """

    def __init__(
        self, name: FHIRPathNode | str, projection: Optional[FHIRPathNode] = None
    ):
        self.name = Literal(name) if isinstance(name, str) else name
        self.projection = projection

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Adds a `String` representation of the input collection to the diagnostic log, using the `name` argument
        as the name in the log. This log should be made available to the user in some appropriate fashion. Does not
        change the input, so returns the input collection as output.

        If the `projection` argument is used, the trace would log the result of evaluating the project expression on the input,
        but still return the input to the trace function unchanged.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            collection (FHIRPathCollection): The input collection.
        """
        log_collection = collection
        if self.projection:
            log_collection = Select(self.projection).evaluate(collection, environment)
        name = self._evaluate_argument(self.name, collection, environment).single()
        name = self.validate_parameter(name, (System.String,)).to_python()
        logger.debug(
            f"FHIRPath trace: {name} - {[str(item.value) if isinstance(item, FHIRPathCollectionItem) else str(item) for item in ensure_list(log_collection)]}"
        )
        return collection


class Now(FHIRPathFunction):
    """
    A representation of the FHIRPath [`now()`](http://hl7.org/fhirpath/N1/#now-datetime) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the current date and time, including timezone offset.

        Returns:
            DateTime: The current date and time, including timezone offset.
        """
        now = datetime.datetime.now(tz=datetime.timezone.utc)
        return FHIRPathCollection(
            [FHIRPathCollectionItem(System.DateTime(value_datetime=now))]
        )


class TimeOfDay(FHIRPathFunction):
    """
    A representation of the FHIRPath [`timeOfDay()`](http://hl7.org/fhirpath/N1/#timeOfDay-time) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the current time.

        Returns:
            Time: The current time.
        """
        return FHIRPathCollection(
            [
                FHIRPathCollectionItem(
                    System.Time(value_time=datetime.datetime.now().time())
                )
            ]
        )


class Today(FHIRPathFunction):
    """
    A representation of the FHIRPath [`today()`](http://hl7.org/fhirpath/N1/#today-date) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the current date.

        Returns:
            Date: The current date.
        """
        return FHIRPathCollection(
            [
                FHIRPathCollectionItem(
                    System.Date(value_date=datetime.datetime.now().date())
                )
            ]
        )


class DefineVariable(FHIRPathFunction):
    """
    A representation of the FHIRPath [`defineVariable()`](http://hl7.org/fhirpath/N1/#defineVariable) function.
    """

    def __init__(
        self,
        name: str | FHIRPathNode,
        projection: FHIRPathNode | FHIRPathCollection | None = None,
    ):
        if isinstance(name, str):
            name = Literal(name)
        if not isinstance(name, FHIRPathNode):
            raise FHIRPathException(
                "defineVariable() `name` argument must be a string literal or a valid FHIRPath."
            )
        self.name = name
        self.projection = projection

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Defines a variable in the FHIRPath environment.

        Returns:
            FHIRPathCollection: The input collection, unchanged.
        """
        # ----------------------------------------------------------
        # Unsure about whether this is needed or a bug in the official FHIRPath test suite
        local_environment = environment.copy()
        if collection:
            local_environment.delete_environmental(r"%context")
        # ----------------------------------------------------------
        if self.projection:
            projection = self._evaluate_argument(
                self.projection, collection, local_environment
            )
        else:
            projection = collection
        # Evaluate the name argument
        name = self._evaluate_argument(self.name, collection, environment).single()
        # If the name evaluates empty is empty, return an empty collection
        if name is None:
            return FHIRPathCollection()
        # Validate that the name is a string and convert it to a Python string.
        name = self.validate_parameter(name, (System.String,)).to_python()

        if environment.get(f"%{name}", None):
            raise FHIRPathEvaluationError(
                f"Variable %{name} is already defined in the environment."
            )
        environment.set_environmental(f"%{name}", [item for item in projection])
        return collection


class BoundaryFunction(FHIRPathFunction, ABC):
    """Abstract base class for boundary functions in FHIRPath."""

    requires_value = True

    #: The greatest precision a decimal boundary can be computed to.
    MAX_DECIMAL_PRECISION = 28
    #: Decimals with this many digits or this large an exponent have no boundary.
    MAX_DECIMAL_SIZE = 1000
    #: The precision used when none is given, per input type.
    _DEFAULT_PRECISION = {
        System.Decimal: 8,
        System.Quantity: 8,
        System.Date: 4,
        System.DateTime: 17,
        System.Time: 9,
    }
    #: Timezone offsets (hours, minutes) assumed for a DateTime without one: the
    #: earliest (UTC+14:00) for the low boundary, the latest (UTC-12:00) for the high.
    _DEFAULT_TIMEZONE: dict[str, tuple[int, int]] = {"low": (14, 0), "high": (-12, 0)}

    #: The boundary computed by this function.
    _DIRECTION: Direction

    _SPECS = {
        System.Date: _TemporalSpec(
            full_digits=8,
            base_attr="year",
            base_digits=4,
            components=_DATE_COMPONENTS,
        ),
        System.DateTime: _TemporalSpec(
            full_digits=17,
            base_attr="year",
            base_digits=4,
            components=_DATE_COMPONENTS
            + (
                _Component("hour", 10, 0, 23),
                _Component("minute", 12, 0, 59),
            ),
            seconds=_SecondSpec(int_digits=14, frac_digits=17),
        ),
        System.Time: _TemporalSpec(
            full_digits=9,
            base_attr="hour",
            base_digits=2,
            components=(_Component("minute", 4, 0, 59),),
            seconds=_SecondSpec(int_digits=6, frac_digits=9),
        ),
    }

    def __init__(self, precision: int | FHIRPathNode | None = None):
        if precision is not None:
            if isinstance(precision, int):
                precision = Literal(precision)
            elif not isinstance(precision, FHIRPathNode):
                raise FHIRPathException(
                    "LowBoundary() `precision` argument must be an integer, FHIRPath, or None."
                )
        self.precision = precision

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the boundary of the single input value to the given precision.

        Integers are converted to decimals, and a quantity's value is bounded keeping its unit.
        Without a precision, the greatest precision of the input's type is used.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The boundary, or an empty collection if the input is empty
                or the precision is not supported.

        Raises:
            FHIRPathException: If the input collection contains more than one item.
        """
        if not collection:
            return FHIRPathCollection()
        value = self._validate_as_singleton(collection)
        try:
            value = self.validate_parameter(
                value,
                (System.Decimal, System.Quantity, System.Date, System.DateTime, System.Time),
            )
        except FHIRPathRuntimeError:
            # A number beyond the range of a FHIRPath Decimal has no boundary
            return FHIRPathCollection()
        if self.precision is not None:
            precision = self._evaluate_argument(
                self.precision, collection, environment
            ).single()
            if precision is None:
                return FHIRPathCollection()
            precision = self.validate_parameter(
                precision, (System.Integer,)
            ).to_python()
        else:
            precision = self._DEFAULT_PRECISION[type(value)]

        direction = self._DIRECTION
        if isinstance(value, System.Quantity):
            boundary = self._get_decimal_boundary(value.value, precision, direction)
            if boundary is not None:
                boundary = System.Quantity(boundary, value.unit)
        elif isinstance(value, System.Decimal):
            boundary = self._get_decimal_boundary(value, precision, direction)
        else:
            boundary = self._get_datetime_boundary(value, precision, direction)
        if boundary is None:
            return FHIRPathCollection()
        return FHIRPathCollection.wrap(boundary)

    # ------------------------------------------------------------------
    # Decimals
    # ------------------------------------------------------------------
    @classmethod
    def _get_decimal_boundary(
        cls, value, precision: int, direction: Direction
    ) -> "System.Decimal | None":
        """The boundary of a decimal *value* to *precision* fractional digits.

        The value stands for the interval of half a unit of its last given digit
        around it (`1.587` for `[1.5865, 1.5875]`). The boundary is worked out on
        the magnitude: the high boundary rounds half up, the low boundary truncates.
        The boundaries of a negative value are the negated opposite boundaries of
        its magnitude, so `(-1.587).lowBoundary(2)` is `-1.59`.

        Returns:
            The boundary, or `None` if *precision* is negative or beyond
            `MAX_DECIMAL_PRECISION`, or the value is not a finite, normal-size number.
        """
        if not 0 <= precision <= cls.MAX_DECIMAL_PRECISION:
            return None
        try:
            # Keeps the digits as given (`9.5E+2` is precise to the tens)
            number = System.Decimal(value).to_python()
        except FHIRPathRuntimeError:
            return None  # infinite or beyond the range of a FHIRPath Decimal
        sign, digits, exponent = number.as_tuple()
        assert isinstance(exponent, int)
        if (
            len(digits) >= cls.MAX_DECIMAL_SIZE
            or abs(exponent) >= cls.MAX_DECIMAL_SIZE
        ):
            return None

        unit = PythonDecimal(1).scaleb(-precision)
        with localcontext() as context:
            context.prec = 2 * cls.MAX_DECIMAL_SIZE + cls.MAX_DECIMAL_PRECISION
            if number.is_zero():
                # Zero has the interval [-0.5, 0.5] whatever its precision
                half = PythonDecimal("0.5")
                if direction == "high":
                    boundary = half.quantize(unit, rounding=ROUND_HALF_UP)
                else:
                    boundary = -half.quantize(unit, rounding=ROUND_DOWN)
                return System.Decimal(boundary)
            magnitude = abs(number)
            half = PythonDecimal(5).scaleb(exponent - 1)
            high = (direction == "high") != bool(sign)
            if high:
                boundary = (magnitude + half).quantize(unit, rounding=ROUND_HALF_UP)
            else:
                boundary = (magnitude - half).quantize(unit, rounding=ROUND_DOWN)
            return System.Decimal(-boundary if sign else boundary)

    # ------------------------------------------------------------------
    # Date / DateTime / Time
    # ------------------------------------------------------------------
    def _get_datetime_boundary(self, value, precision: int, direction: Direction):
        spec = self._SPECS[type(value)]

        if precision > spec.full_digits:
            return None
        if precision < spec.base_digits:
            raise FHIRPathEvaluationError(
                f"precision {precision} is below the smallest component "
                f"({spec.base_attr}) of a {type(value).__name__}"
            )

        # Start from a copy so other fields (e.g. timezone shift) are preserved
        result = {f.name: getattr(value, f.name) for f in fields(value)}
        filled = {spec.base_attr: getattr(value, spec.base_attr)}

        for comp in spec.components:
            if comp.digits > precision:
                result[comp.attr] = None  # beyond requested precision: dropped
                continue
            part = getattr(value, comp.attr)
            if part is None:
                part = comp.default(direction, filled)
            result[comp.attr] = part
            filled[comp.attr] = part

        if spec.seconds is not None:
            result["second"] = self._get_second_boundary(
                value.second, precision, direction, spec.seconds
            )
            frac_digits = max(0, precision - spec.seconds.int_digits)
            result["fraction_digits"] = (
                frac_digits if result["second"] is not None else 0
            )

        if isinstance(value, System.DateTime):
            if result["hour"] is None:
                # A date has no timezone
                result["hour_shift"] = result["minute_shift"] = None
            elif value.hour_shift is None:
                result["hour_shift"], result["minute_shift"] = (
                    self._DEFAULT_TIMEZONE[direction]
                )

        return type(value)(**result)

    @staticmethod
    def _get_second_boundary(
        second, precision: int, direction: Direction, spec: _SecondSpec
    ):
        int_digits, frac_digits = spec

        if precision < int_digits:
            return None  # seconds are beyond requested precision

        if second is None:
            if direction == "low":
                return 0.0
            return 59.999 if precision >= frac_digits else 59

        if precision < frac_digits:
            # Fractional part is beyond precision: shed it toward the boundary
            return math.floor(second) if direction == "low" else math.ceil(second)

        if direction == "high" and precision == frac_digits:
            return BoundaryFunction._pad_fraction_with_nines(second, precision, spec)
        return second

    @staticmethod
    def _pad_fraction_with_nines(second, precision: int, spec: _SecondSpec):
        """Fill the unspecified fractional digits of `second` with 9s."""
        int_digits, frac_digits = spec
        max_decimals = frac_digits - int_digits

        seconds = PythonDecimal(str(second))
        if abs(int(seconds.as_tuple().exponent)) >= max_decimals:
            return second  # already has all fractional digits

        ten = PythonDecimal(10)
        padding = ten ** -(frac_digits - precision) - ten**-max_decimals
        return float(seconds + padding)


class LowBoundary(BoundaryFunction):
    """
    A representation of the FHIRPath [`lowBoundary()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#lowboundaryprecision-integer-decimal--quantity--date--datetime--time) function.

    Returns the least possible value of the input to the given precision: the lowest
    decimal or quantity value within its precision, or the earliest possible moment of a
    date, datetime or time.
    """

    _DIRECTION = "low"


class HighBoundary(BoundaryFunction):
    """
    A representation of the FHIRPath [`highBoundary()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#highboundaryprecision-integer-decimal--quantity--date--datetime--time) function.

    Returns the greatest possible value of the input to the given precision: the highest
    decimal or quantity value within its precision, or the latest possible moment of a
    date, datetime or time.
    """

    _DIRECTION = "high"


class Precision(FHIRPathFunction):
    """
    A representation of the FHIRPath [`precision()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#precision--integer) function.
    """

    requires_value = True

    # Cumulative digits of precision contributed by each temporal component
    _TEMPORAL_DIGITS: dict[type, tuple[tuple[str, int], ...]] = {
        System.Date: (("year", 4), ("month", 6), ("day", 8)),
        System.DateTime: (
            ("year", 4),
            ("month", 6),
            ("day", 8),
            ("hour", 10),
            ("minute", 12),
            ("second", 14),
        ),
        System.Time: (("hour", 2), ("minute", 4), ("second", 6)),
    }

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the number of digits of precision of the input value.

        For decimals, this is the number of digits after the decimal point
        (including trailing zeros). For dates, datetimes and times, this is the
        number of digits in the most precise component given, e.g. `4` for a year,
        `17` for a datetime with milliseconds, or `9` for a time with milliseconds.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: A collection with a single `Integer`, or empty if the input is empty.

        Raises:
            FHIRPathException: If the input collection contains more than one item.
        """
        if not collection:
            return FHIRPathCollection()
        value = self._validate_as_singleton(collection)
        value = self.validate_parameter(
            value, (System.Decimal, System.Date, System.DateTime, System.Time)
        )
        if isinstance(value, System.Decimal):
            exponent = value.as_tuple().exponent
            precision = max(0, -exponent) if isinstance(exponent, int) else 0
        else:
            precision = 0
            for attr, digits in self._TEMPORAL_DIGITS[type(value)]:
                if getattr(value, attr) is None:
                    break
                precision = digits
            if getattr(value, "second", None) is not None:
                precision += value.fraction_digits
        return FHIRPathCollection.wrap(System.Integer(precision))


class Pathname(FHIRPathFunction):
    """
    A representation of the FHIRPath [`pathname()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#pathnameshort--boolean--collection) function.

    Attributes:
        short (bool | FHIRPathNode, optional): Whether to leave out the indexers of elements that are not lists.
    """

    #: Environment variables holding the resources whose paths can be reported.
    _ROOT_VARIABLES = ("%rootResource", "%resource", "%context")

    def __init__(self, short: bool | FHIRPathNode | None = None):
        if isinstance(short, bool):
            short = Literal(short)
        elif short is not None and not isinstance(short, FHIRPathNode):
            raise FHIRPathException(
                "pathname() `short` argument must be a boolean, FHIRPath, or None."
            )
        self.short = short

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the direct path of each item of the input collection within the input resource,
        using only element names and indexers, e.g. `'Observation.component[0].code[0].coding[0]'`.

        Items that were computed rather than navigated to (literals, results of string or math
        operations, ...) and items outside the input resource are left out of the result.
        By default every element is indexed; with `short` set to `true`, only list elements are.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: One `String` per input item that has a path, in input order.
        """
        if not collection:
            return FHIRPathCollection()
        short = False
        if self.short is not None:
            value = self._evaluate_argument(self.short, collection, environment).single()
            if value is not None:
                short = self.validate_parameter(value, (System.Boolean,)).to_python()
        roots = self._input_resources(environment)
        paths = []
        for item in collection._items:
            path = self._path_of(item, roots, short)
            if path is not None:
                paths.append(System.String(path))
        return FHIRPathCollection.wrap(paths)

    @classmethod
    def _input_resources(cls, environment: FHIRPathEnvironment) -> set[int]:
        """Identities of the values that paths may start from."""
        roots: set[int] = set()
        for variable in cls._ROOT_VARIABLES:
            for value in ensure_list(environment.get(variable, None)):
                if isinstance(value, FHIRPathCollectionItem):
                    value = value.value
                if value is not None:
                    roots.add(id(value))
        return roots

    @staticmethod
    def _path_of(
        item: FHIRPathCollectionItem, roots: set[int], short: bool
    ) -> str | None:
        """The path of *item* within one of the *roots*, or `None` if it has none."""
        if item.accessor is None:
            # Only an input resource itself has a path without having been navigated to
            if id(item.value) in roots:
                return _root_label(item.value) or None
            return None
        segments = []
        accessor: ElementAccessor | None = item.accessor
        while accessor is not None and not isinstance(accessor, RootAccessor):
            if accessor.element:
                index = accessor.index
                if short and not accessor.is_list:
                    index = None
                elif not short and index is None:
                    index = 0
                segments.append(
                    accessor.element if index is None else f"{accessor.element}[{index}]"
                )
            accessor = accessor.parent
        if accessor is None or id(accessor.get()) not in roots:
            return None  # outside the input resource
        label = _root_label(accessor.get())
        if label:
            segments.append(label)
        return ".".join(reversed(segments))


class TemporalComponentFunction(FHIRPathFunction, ABC):
    """
    Abstract base class of the FHIRPath functions that [extract a component](https://build.fhir.org/ig/HL7/FHIRPath/en/#extract-datedatetimetime-components)
    of a `Date`, `DateTime` or `Time` value.

    Subclasses declare the types they accept in `_TYPES` and implement `_extract`.
    """

    requires_value = True

    #: The accepted types, in the order an input is converted to them.
    _TYPES: tuple[type, ...]

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the component of the single input value.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The component, or an empty collection if the input is empty,
                is not of an accepted type, or does not contain the component.

        Raises:
            FHIRPathException: If the input collection contains more than one item.
        """
        if not collection:
            return FHIRPathCollection()
        value = self._validate_as_singleton(collection)
        try:
            value = self.validate_parameter(value, self._TYPES)
        except FHIRPathTypeError:
            return FHIRPathCollection()
        component = self._extract(value)
        if component is None:
            return FHIRPathCollection()
        return FHIRPathCollection.wrap(component)

    def _extract(self, value):
        """The component of *value*, or `None` if it is not present."""
        raise NotImplementedError


class _AttributeOf(TemporalComponentFunction, ABC):
    """Extracts a component stored as an attribute of the temporal literal."""

    _ATTRIBUTE: str

    def _extract(self, value):
        component = getattr(value, self._ATTRIBUTE)
        return System.Integer(int(component)) if component is not None else None


class YearOf(_AttributeOf):
    """
    A representation of the FHIRPath [`yearOf()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#yearof-integer) function.

    Returns the year component of a `Date` or `DateTime`.
    """

    _TYPES = (System.DateTime, System.Date)
    _ATTRIBUTE = "year"


class MonthOf(_AttributeOf):
    """
    A representation of the FHIRPath [`monthOf()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#monthof-integer) function.

    Returns the month component of a `Date` or `DateTime`.
    """

    _TYPES = (System.DateTime, System.Date)
    _ATTRIBUTE = "month"


class DayOf(_AttributeOf):
    """
    A representation of the FHIRPath [`dayOf()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#dayof-integer) function.

    Returns the day component of a `Date` or `DateTime`.
    """

    _TYPES = (System.DateTime, System.Date)
    _ATTRIBUTE = "day"


class HourOf(_AttributeOf):
    """
    A representation of the FHIRPath [`hourOf()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#hourof-integer) function.

    Returns the hour component of a `DateTime` or `Time`.
    """

    _TYPES = (System.DateTime, System.Time)
    _ATTRIBUTE = "hour"


class MinuteOf(_AttributeOf):
    """
    A representation of the FHIRPath [`minuteOf()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#minuteof-integer) function.

    Returns the minute component of a `DateTime` or `Time`.
    """

    _TYPES = (System.DateTime, System.Time)
    _ATTRIBUTE = "minute"


class SecondOf(_AttributeOf):
    """
    A representation of the FHIRPath [`secondOf()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#secondof-integer) function.

    Returns the whole seconds of a `DateTime` or `Time`, without the milliseconds.
    """

    _TYPES = (System.DateTime, System.Time)
    _ATTRIBUTE = "second"


class MillisecondOf(TemporalComponentFunction):
    """
    A representation of the FHIRPath [`millisecondOf()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#millisecondof-integer) function.

    Returns the millisecond component of a `DateTime` or `Time`, which is present only
    if the value gives fractional seconds (`@T10:30:00.5` has 500 milliseconds).
    """

    _TYPES = (System.DateTime, System.Time)

    def _extract(self, value):
        if value.second is None or not value.fraction_digits:
            return None
        seconds = PythonDecimal(str(value.second))
        return System.Integer(int((seconds - int(seconds)) * 1000))


class TimezoneOffsetOf(TemporalComponentFunction):
    """
    A representation of the FHIRPath [`timezoneOffsetOf()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#timezoneoffsetof-decimal) function.

    Returns the timezone offset of a `DateTime` in hours, with fractional hours as decimals
    (`-7.5` for `-07:30`).
    """

    _TYPES = (System.DateTime,)

    def _extract(self, value):
        if value.hour_shift is None or value.minute_shift is None:
            return None
        minutes = value.hour_shift * 60 + value.minute_shift
        return System.Decimal(str(minutes / 60))


class DateOf(TemporalComponentFunction):
    """
    A representation of the FHIRPath [`dateOf()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#dateof-date) function.

    Returns the date component of a `Date` or `DateTime`, to the precision of the input.
    """

    _TYPES = (System.DateTime, System.Date)

    def _extract(self, value):
        return System.Date(year=value.year, month=value.month, day=value.day)


class TimeOf(TemporalComponentFunction):
    """
    A representation of the FHIRPath [`timeOf()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#timeof-time) function.

    Returns the time component of a `DateTime`, without its timezone offset
    (FHIRPath `Time` values have none).
    """

    _TYPES = (System.DateTime,)

    def _extract(self, value):
        if value.hour is None:
            return None
        return System.Time(
            hour=value.hour,
            minute=value.minute,
            second=value.second,
            hour_shift=None,
            minute_shift=None,
            fraction_digits=value.fraction_digits,
        )
