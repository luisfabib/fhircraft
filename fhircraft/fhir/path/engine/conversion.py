"""
FHIRPath defines both implicit and explicit conversion. Implicit conversions occur automatically, as opposed to explicit conversions
that require a function in this section to be called explicitly.

This module implements the explicit conversion functions of the
[Conversion](https://build.fhir.org/ig/HL7/FHIRPath/en/#conversion) section of the specification.
"""

import re
from collections.abc import Mapping
from datetime import date, datetime, time
from decimal import Decimal as PythonDecimal, InvalidOperation
from typing import Any, Callable

from fhircraft.exceptions import (
    FHIRPathException,
    FHIRPathRuntimeError,
    FHIRPathTypeError,
)
from fhircraft.fhir.path.engine.core import (
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathFunction,
    FHIRPathNode,
    Literal,
)
from fhircraft.fhir.path.engine.literals import (
    CALENDAR_DURATIONS,
    Boolean,
    Date,
    DateTime,
    FHIRPathLiteral,
    Integer,
    Long,
    Quantity,
    String,
    Time,
)
from fhircraft.fhir.path.engine.literals import Decimal as FHIRPathDecimal
from fhircraft.fhir.path.engine.literals import format_decimal
from fhircraft.fhir.path.environment import FHIRPathEnvironment

__all__ = [
    "Iif",
    "ToBoolean",
    "ConvertsToBoolean",
    "ToInteger",
    "ConvertsToInteger",
    "ToLong",
    "ConvertsToLong",
    "ToDate",
    "ConvertsToDate",
    "ToDateTime",
    "ConvertsToDateTime",
    "ToDecimal",
    "ConvertsToDecimal",
    "ToQuantity",
    "ConvertsToQuantity",
    "ToString",
    "ConvertsToString",
    "ToTime",
    "ConvertsToTime",
]

# -------------------------------------------------------------------------------
# Ranges and string formats
# -------------------------------------------------------------------------------

_INTEGER_RANGE = (-(2**31), 2**31 - 1)
_LONG_RANGE = (-(2**63), 2**63 - 1)

_INTEGER_STRING = re.compile(r"(\+|-)?\d+")
_DECIMAL_STRING = re.compile(r"(\+|-)?\d+(\.\d+)?")
# The specification's examples also convert Long-formatted strings ('42L') to Decimal.
_LONG_DECIMAL_STRING = re.compile(r"(\+|-)?\d+L")
_QUANTITY_STRING = re.compile(
    r"(?P<value>(\+|-)?\d+(\.\d+)?)\s*('(?P<unit>[^']+)'|(?P<time>[a-zA-Z]+))?"
)

_BOOLEAN_STRINGS = {
    **{text: True for text in ("true", "t", "yes", "y", "1", "1.0")},
    **{text: False for text in ("false", "f", "no", "n", "0", "0.0")},
}

_DATE_PATTERN = r"(?P<year>\d{4})(?:-(?P<month>\d{2})(?:-(?P<day>\d{2}))?)?"
_TIME_PATTERN = (
    r"(?P<hour>\d{2})(?::(?P<minute>\d{2})"
    r"(?::(?P<second>\d{2})(?:\.(?P<fraction>\d+))?)?)?"
)
_ZONE_PATTERN = r"(?P<zone>Z|[+-]\d{2}:\d{2})"
_DEFAULT_DATE_FORMAT = re.compile(_DATE_PATTERN)
_DEFAULT_DATETIME_FORMAT = re.compile(
    rf"{_DATE_PATTERN}(?:T(?:{_TIME_PATTERN}{_ZONE_PATTERN}?)?)?"
)
_DEFAULT_TIME_FORMAT = re.compile(rf"{_TIME_PATTERN}{_ZONE_PATTERN}?")

# -------------------------------------------------------------------------------
# Calendar durations
# -------------------------------------------------------------------------------

#: The UCUM definite-duration unit corresponding to each calendar duration.
_CALENDAR_TO_UCUM = {
    "year": "a",
    "month": "mo",
    "week": "wk",
    "day": "d",
    "hour": "h",
    "minute": "min",
    "second": "s",
    "millisecond": "ms",
}
_UCUM_TO_CALENDAR = {ucum: calendar for calendar, ucum in _CALENDAR_TO_UCUM.items()}

#: Calendar durations in milliseconds, with FHIRPath's 1 year = 365 days and 1 month = 30 days.
_CALENDAR_MILLISECONDS = {
    "year": 365 * 86_400_000,
    "month": 30 * 86_400_000,
    "week": 7 * 86_400_000,
    "day": 86_400_000,
    "hour": 3_600_000,
    "minute": 60_000,
    "second": 1_000,
    "millisecond": 1,
}


def _convert_calendar(amount: Any, source: str, target: str) -> PythonDecimal:
    """*amount* of the calendar duration *source* in *target*, by the shortest chain."""
    amount = PythonDecimal(amount)
    if {source, target} == {"year", "month"}:
        # 1 year = 12 months, not 12 * 30 days
        result = amount * 12 if source == "year" else amount / 12
    else:
        result = amount * _CALENDAR_MILLISECONDS[source] / _CALENDAR_MILLISECONDS[target]
    # Drop the trailing zeros of exact results (7 days is 1 'wk', not 1.000... 'wk')
    return result.quantize(1) if result == result.to_integral_value() else result


# -------------------------------------------------------------------------------
# Input normalization
# -------------------------------------------------------------------------------


def _primitive_value(value: Any) -> Any:
    """The value of a FHIR primitive, or *value* itself."""
    from fhircraft.fhir.resources.base import FHIRPrimitiveModel

    return value.value if isinstance(value, FHIRPrimitiveModel) else value


def _fhir_quantity(value: Any) -> Quantity | None:
    """A FHIR Quantity (model or JSON) as a FHIRPath Quantity, keeping its exact amount.

    Follows the FHIR mapping of Quantity: it needs a value and a code from UCUM or
    the FHIRPath calendar units. Any other value gives `None`.
    """
    from fhircraft.fhir.path.conversion import _is_fhir_quantity
    from fhircraft.fhir.resources.base import FHIRBaseModel

    if isinstance(value, FHIRBaseModel) and (
        getattr(type(value), "_type", None) == "Quantity" or Quantity.is_quantity(value)
    ):
        amount = _primitive_value(getattr(value, "value", None))
        code = _primitive_value(getattr(value, "code", None))
        system = _primitive_value(getattr(value, "system", None))
    elif isinstance(value, Mapping):
        amount, code, system = value.get("value"), value.get("code"), value.get("system")
    else:
        return None
    if not _is_fhir_quantity(amount, code, system):
        return None
    return Quantity(amount, str(code))


def _as_literal(value: Any) -> FHIRPathLiteral | None:
    """The FHIRPath literal an input item represents, or `None` if it has none.

    FHIR primitives map through their FHIR type (`code` is a String, `integer64` a
    Long, ...), FHIR Quantities through `_fhir_quantity`, and plain Python values
    through their Python type. Decimals outside the FHIRPath Decimal range have no
    literal.
    """
    from fhircraft.fhir.path.conversion import to_fhirpath_literal

    if isinstance(value, FHIRPathLiteral):
        return value
    quantity = _fhir_quantity(value)
    if quantity is not None:
        return quantity
    try:
        literal = to_fhirpath_literal(value)
    except (FHIRPathTypeError, FHIRPathRuntimeError, TypeError):
        return None
    if isinstance(literal, FHIRPathDecimal) and not FHIRPathDecimal.in_range(literal):
        return None
    return literal


def _in_range(value: int, bounds: tuple[int, int]) -> bool:
    return bounds[0] <= value <= bounds[1]


def _string_argument(
    function: FHIRPathFunction,
    argument: FHIRPathNode | None,
    collection: FHIRPathCollection,
    environment: FHIRPathEnvironment,
    name: str,
) -> str | None:
    """Evaluate an optional String argument; an empty result counts as not given."""
    if argument is None:
        return None
    result = function._evaluate_argument(argument, collection, environment)
    if not result:
        return None
    if len(result) > 1:
        raise FHIRPathRuntimeError(
            f"FHIRPath function {function} expected a single {name} argument, "
            f"instead got {len(result)} items."
        )
    value = _primitive_value(result[0])
    if not isinstance(value, str):
        raise FHIRPathRuntimeError(
            f"FHIRPath function {function} expected a String {name} argument, "
            f"instead got {type(value).__name__}."
        )
    return value


def _argument_node(argument: str | FHIRPathNode | None) -> FHIRPathNode | None:
    if argument is None or isinstance(argument, FHIRPathNode):
        return argument
    if isinstance(argument, str):
        return Literal(String(argument))
    raise FHIRPathRuntimeError(
        f"Expected a string literal or a FHIRPath expression, got {type(argument).__name__}."
    )


# -------------------------------------------------------------------------------
# Temporal parsing
# -------------------------------------------------------------------------------


def _zone_shifts(zone: str | None) -> tuple[int | None, int | None]:
    """The (hour, minute) shifts of a `Z`, `+hh:mm` or `+hhmm` zone, stored as literals do."""
    if zone is None:
        return None, None
    if zone == "Z":
        return 0, 0
    digits = zone[1:].replace(":", "")
    hours, minutes = int(digits[:2]), int(digits[2:])
    if hours > 14 or minutes > 59 or (hours == 14 and minutes):
        raise ValueError(f"Invalid timezone offset {zone!r}")
    total = (-1 if zone[0] == "-" else 1) * (hours * 60 + minutes)
    return total // 60, total % 60


def _seconds(second: str | None, fraction: str | None) -> tuple[float | None, int]:
    if second is None:
        return None, 0
    value = int(second)
    if value > 59:
        raise ValueError(f"Invalid second {second!r}")
    if not fraction:
        return float(value), 0
    return value + float(f"0.{fraction}"), min(len(fraction), 3)


def _validate_date(year: int, month: int | None, day: int | None) -> None:
    date(year, month or 1, day or 1)


def _validate_time(hour: int | None, minute: int | None) -> None:
    if hour is not None:
        time(hour, minute or 0)


def _make_date(parts: dict[str, Any]) -> Date | None:
    try:
        year = int(parts["year"])
        month = int(parts["month"]) if parts.get("month") else None
        day = int(parts["day"]) if parts.get("day") and month is not None else None
        _validate_date(year, month, day)
    except (TypeError, ValueError):
        return None
    return Date(year=year, month=month, day=day)


def _make_datetime(parts: dict[str, Any]) -> DateTime | None:
    """A DateTime from parsed components; a zone is kept only with a time."""
    try:
        year = int(parts["year"])
        month, day, hour, minute = (
            int(parts[key]) if parts.get(key) is not None else None
            for key in ("month", "day", "hour", "minute")
        )
        second, fraction_digits = _seconds(parts.get("second"), parts.get("fraction"))
        hour_shift, minute_shift = (
            _zone_shifts(parts.get("zone")) if hour is not None else (None, None)
        )
        _validate_date(year, month, day)
        _validate_time(hour, minute)
    except (TypeError, ValueError):
        return None
    return DateTime(
        year=year,
        month=month,
        day=day,
        hour=hour,
        minute=minute,
        second=second,
        hour_shift=hour_shift,
        minute_shift=minute_shift,
        fraction_digits=fraction_digits,
    )


def _make_time(parts: dict[str, Any]) -> Time | None:
    try:
        hour = int(parts["hour"])
        minute = int(parts["minute"]) if parts.get("minute") is not None else None
        second, fraction_digits = (
            _seconds(parts.get("second"), parts.get("fraction"))
            if minute is not None
            else (None, 0)
        )
        hour_shift, minute_shift = _zone_shifts(parts.get("zone"))
        _validate_time(hour, minute)
    except (TypeError, ValueError):
        return None
    return Time(
        hour=hour,
        minute=minute,
        second=second,
        hour_shift=hour_shift,
        minute_shift=minute_shift,
        fraction_digits=fraction_digits,
    )


_MONTH_NAMES = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
)

#: Date/time format codes, longest first, mapped to (component, regex).
_FORMAT_CODES: tuple[tuple[str, str, str], ...] = (
    ("yyyy", "year", r"\d{4}"),
    ("yy", "year2", r"\d{2}"),
    ("MMMM", "month_name", "|".join(_MONTH_NAMES)),
    ("MMM", "month_abbr", "|".join(name[:3] for name in _MONTH_NAMES)),
    ("MM", "month", r"\d{2}"),
    ("M", "month", r"\d{1,2}"),
    ("dd", "day", r"\d{2}"),
    ("d", "day", r"\d{1,2}"),
    ("HH", "hour", r"\d{2}"),
    ("H", "hour", r"\d{1,2}"),
    ("hh", "hour12", r"\d{2}"),
    ("h", "hour12", r"\d{1,2}"),
    ("mm", "minute", r"\d{2}"),
    ("m", "minute", r"\d{1,2}"),
    ("ss", "second", r"\d{2}"),
    ("s", "second", r"\d{1,2}"),
    ("a", "meridiem", r"AM|PM|A|P"),
    ("Z", "zone", r"Z|[+-]\d{2}:?\d{2}"),
)


def _compile_format(template: str) -> re.Pattern[str]:
    """Compile a date/time format template into a regex with one group per component.

    Characters that are not format codes match literally. Runs of `S` are the
    fraction of a second, one digit per `S`. The optional time zone name code (`z`)
    is not supported.
    """
    pattern, components, position = [], set(), 0
    while position < len(template):
        if template[position] == "S":
            end = position
            while end < len(template) and template[end] == "S":
                end += 1
            code, component, regex = (
                template[position:end],
                "fraction",
                rf"\d{{{end - position}}}",
            )
        elif template[position] == "z":
            raise FHIRPathRuntimeError(
                "The time zone name format code 'z' is not supported."
            )
        else:
            code, component, regex = next(
                (
                    (code, component, regex)
                    for code, component, regex in _FORMAT_CODES
                    if template.startswith(code, position)
                ),
                (template[position], None, re.escape(template[position])),
            )
        if component is None:
            pattern.append(regex)
        else:
            if component in components:
                raise FHIRPathRuntimeError(
                    f"Format {template!r} repeats the {component} component."
                )
            components.add(component)
            pattern.append(f"(?P<{component}>{regex})")
        position += len(code)
    return re.compile("".join(pattern), re.IGNORECASE)


def _parse_with_format(text: str, template: str) -> dict[str, Any] | None:
    """The date/time components of *text* read with a format *template*, normalized."""
    match = _compile_format(template).fullmatch(text)
    if match is None:
        return None
    parts = {key: value for key, value in match.groupdict().items() if value is not None}
    if "year2" in parts:
        # Two-digit years: 00-49 are 2000-2049, 50-99 are 1950-1999
        two_digits = int(parts.pop("year2"))
        parts["year"] = str(2000 + two_digits if two_digits < 50 else 1900 + two_digits)
    for name_key, length in (("month_name", None), ("month_abbr", 3)):
        if name_key in parts:
            name = parts.pop(name_key).lower()
            parts["month"] = str(
                next(
                    index
                    for index, month in enumerate(_MONTH_NAMES, start=1)
                    if month[:length].lower() == name
                )
            )
    if "hour12" in parts:
        hour = int(parts.pop("hour12"))
        if not 1 <= hour <= 12:
            return None
        meridiem = parts.pop("meridiem", "").upper()
        if meridiem.startswith("P"):
            hour = hour % 12 + 12
        elif meridiem.startswith("A"):
            hour = hour % 12
        parts["hour"] = str(hour)
    parts.pop("meridiem", None)
    if "zone" in parts and parts["zone"].upper() == "Z":
        parts["zone"] = "Z"
    if "year" not in parts:
        return None
    return parts


def _string_to_date(text: str, template: str | None = None) -> Date | None:
    if template is not None:
        parts = _parse_with_format(text, template)
    else:
        match = _DEFAULT_DATE_FORMAT.fullmatch(text)
        parts = match.groupdict() if match else None
    if parts is None or (parts.get("day") is not None and parts.get("month") is None):
        return None
    return _make_date(parts)


def _string_to_datetime(text: str, template: str | None = None) -> DateTime | None:
    if template is not None:
        parts = _parse_with_format(text, template)
    else:
        match = _DEFAULT_DATETIME_FORMAT.fullmatch(text)
        parts = match.groupdict() if match else None
    if parts is None:
        return None
    # Each component needs all the larger ones: no hour without a day, and so on
    present = [parts.get(key) is not None for key in ("month", "day", "hour", "minute", "second")]
    if any(later and not earlier for earlier, later in zip(present, present[1:])):
        return None
    if parts.get("fraction") is not None and parts.get("second") is None:
        return None
    return _make_datetime(parts)


def _string_to_time(text: str) -> Time | None:
    match = _DEFAULT_TIME_FORMAT.fullmatch(text)
    return _make_time(match.groupdict()) if match else None


# -------------------------------------------------------------------------------
# Conversions
# -------------------------------------------------------------------------------


def _to_boolean(value: Any) -> bool | None:
    literal = _as_literal(value)
    if isinstance(literal, Boolean):
        return literal.value
    if isinstance(literal, (Integer, Long)):
        return {1: True, 0: False}.get(int(literal))
    if isinstance(literal, FHIRPathDecimal):
        return True if literal == 1 else False if literal == 0 else None
    if isinstance(literal, String):
        return _BOOLEAN_STRINGS.get(str(literal).lower())
    return None


def _to_whole_number(
    value: Any, bounds: tuple[int, int], literal_type: type[Integer] | type[Long]
) -> Integer | Long | None:
    literal = _as_literal(value)
    if isinstance(literal, Boolean):
        number = int(literal.value)
    elif isinstance(literal, (Integer, Long)):
        number = int(literal)
    elif isinstance(literal, String) and _INTEGER_STRING.fullmatch(literal):
        number = int(literal)
    else:
        return None
    return literal_type(number) if _in_range(number, bounds) else None


def _to_integer(value: Any) -> Integer | None:
    return _to_whole_number(value, _INTEGER_RANGE, Integer)  # type: ignore[return-value]


def _to_long(value: Any) -> Long | None:
    return _to_whole_number(value, _LONG_RANGE, Long)  # type: ignore[return-value]


def _to_decimal(value: Any) -> FHIRPathDecimal | None:
    literal = _as_literal(value)
    try:
        if isinstance(literal, Boolean):
            return FHIRPathDecimal("1.0" if literal.value else "0.0")
        if isinstance(literal, (Integer, Long)):
            return FHIRPathDecimal(int(literal))
        if isinstance(literal, FHIRPathDecimal):
            return literal
        if isinstance(literal, String):
            if _DECIMAL_STRING.fullmatch(literal):
                return FHIRPathDecimal(str(literal))
            if _LONG_DECIMAL_STRING.fullmatch(literal):
                return FHIRPathDecimal(str(literal)[:-1])
    except FHIRPathRuntimeError:
        return None
    return None


def _string_to_quantity(text: str) -> Quantity | None:
    match = _QUANTITY_STRING.fullmatch(text)
    if match is None:
        return None
    number = match.group("value")
    amount = PythonDecimal(number) if "." in number else int(number)
    if match.group("time") is not None:
        if match.group("time") not in CALENDAR_DURATIONS:
            # Unquoted units must be calendar durations ('1 wk' is not a quantity)
            return None
        return Quantity(amount, match.group("time"))
    return Quantity(amount, match.group("unit") or "1")


def _convert_quantity(quantity: Quantity, target: str) -> Quantity | None:
    """*quantity* in the *target* unit (a UCUM code or a calendar duration), or `None`.

    Conversions are done within the unit system of the source, then the unit is
    changed to the target: `182.5 days` is `0.5 'a'` (365-day years), while
    `182.5 'd'` is about `0.49966 'a'` (UCUM's 365.25-day years).
    """
    source_unit = quantity.unit or "1"
    source_calendar = CALENDAR_DURATIONS.get(source_unit)
    target_calendar = CALENDAR_DURATIONS.get(target)
    if source_unit == target:
        return Quantity(quantity.value, target)
    try:
        if source_calendar is not None:
            target_as_calendar = target_calendar or _UCUM_TO_CALENDAR.get(target)
            if target_as_calendar is not None:
                return Quantity(
                    _convert_calendar(quantity.value, source_calendar, target_as_calendar),
                    target,
                )
            if source_calendar in ("year", "month"):
                # Calendar years and months have no UCUM counterpart beyond time units
                return None
            source_unit = _CALENDAR_TO_UCUM[source_calendar]
        ucum_target = (
            _CALENDAR_TO_UCUM[target_calendar] if target_calendar is not None else target
        )
        # UCUM conversion factors are floats, so is the converted amount: keep the 15
        # significant digits a float holds, without its binary noise (7.0 is 7, and
        # 49.999999999999936 is 50)
        converted = Quantity(float(quantity.value), source_unit).convert_to(ucum_target)
        magnitude = PythonDecimal(f"{float(converted.value):.15g}")
    except (FHIRPathException, ArithmeticError, TypeError, ValueError):
        return None
    if not magnitude.is_finite():
        return None
    return Quantity(magnitude, target)


def _to_quantity(value: Any, unit: str | None = None) -> Quantity | None:
    literal = _as_literal(value)
    if isinstance(literal, Quantity):
        quantity: Quantity | None = literal
    elif isinstance(literal, Boolean):
        quantity = Quantity(PythonDecimal("1.0" if literal.value else "0.0"), "1")
    elif isinstance(literal, (Integer, Long)):
        quantity = Quantity(int(literal), "1")
    elif isinstance(literal, FHIRPathDecimal):
        quantity = Quantity(PythonDecimal(literal), "1")
    elif isinstance(literal, String):
        quantity = _string_to_quantity(str(literal))
    else:
        quantity = None
    if quantity is None or unit is None:
        return quantity
    return _convert_quantity(quantity, unit)


def _to_string(value: Any) -> String | None:
    raw = _primitive_value(value)
    if isinstance(raw, (float, PythonDecimal)) and not isinstance(raw, FHIRPathLiteral):
        # Decimals beyond the FHIRPath Decimal range still have a string representation
        return String(format_decimal(raw)) if PythonDecimal(raw).is_finite() else None
    literal = _as_literal(value)
    if isinstance(literal, Boolean):
        return String("true" if literal.value else "false")
    if isinstance(literal, String):
        return String(literal)
    if isinstance(literal, (Integer, Long)):
        return String(str(int(literal)))
    if isinstance(literal, Quantity) and not PythonDecimal(literal.value).is_finite():
        return None
    if isinstance(literal, (FHIRPathDecimal, Quantity, Date, DateTime, Time)):
        # Their `str()` is their FHIRPath string representation
        return String(str(literal))
    return None


def _to_date(value: Any, template: str | None = None) -> Date | None:
    literal = _as_literal(value)
    if isinstance(literal, DateTime):
        # The date components, without timezone conversion
        day = literal.day if literal.month is not None else None
        return Date(year=literal.year, month=literal.month, day=day)
    if isinstance(literal, Date):
        return literal
    if isinstance(literal, String):
        return _string_to_date(str(literal), template)
    return None


def _to_datetime(value: Any, template: str | None = None) -> DateTime | None:
    literal = _as_literal(value)
    if isinstance(literal, DateTime):
        return literal
    if isinstance(literal, Date):
        # The time components stay empty, not zero
        return DateTime(
            year=literal.year,
            month=literal.month,
            day=literal.day,
            hour=None,
            minute=None,
            second=None,
            hour_shift=None,
            minute_shift=None,
        )
    if isinstance(literal, String):
        return _string_to_datetime(str(literal), template)
    return None


def _to_time(value: Any) -> Time | None:
    literal = _as_literal(value)
    if isinstance(literal, Time):
        return literal
    if isinstance(literal, String):
        return _string_to_time(str(literal))
    return None


# -------------------------------------------------------------------------------
# Functions
# -------------------------------------------------------------------------------


class Iif(FHIRPathFunction):
    """
    A representation of the FHIRPath [`iif()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#iifcriterion-expression-true-result-collection-otherwise-result-collection-collection) function.

    Args:
        criterion (FHIRPathNode): The criterion expression, evaluated as a singleton `Boolean`.
        true_result (FHIRPathNode | FHIRPathCollection): Value returned if `criterion` evaluates to `true`.
        otherwise_result (FHIRPathNode | FHIRPathCollection | None): Value returned otherwise. Defaults to an empty collection.
    """

    def __init__(
        self,
        criterion: FHIRPathNode,
        true_result: FHIRPathNode | FHIRPathCollection,
        otherwise_result: FHIRPathNode | FHIRPathCollection | None = None,
    ):
        self.criterion = criterion
        self.true_result = true_result
        self.otherwise_result = otherwise_result

    @staticmethod
    def _result(
        result: FHIRPathNode | FHIRPathCollection | None,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> FHIRPathCollection:
        if result is None:
            return FHIRPathCollection()
        if isinstance(result, FHIRPathNode):
            return result.evaluate(collection, environment)
        return result

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        An immediate if: returns `true_result` if `criterion` is true, and
        `otherwise_result` (or an empty collection) if it is false or empty.

        The arguments are evaluated with `$this` set to the input value, while
        `$index` keeps its value from the outer context. The criterion is always
        evaluated, even when the input collection is empty, and only the chosen
        result is evaluated. Following singleton evaluation, a criterion that is a
        single non-Boolean item counts as true.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection

        Raises:
            FHIRPathRuntimeError: If the input collection or the criterion has more than one item.
        """
        if len(collection) > 1:
            raise FHIRPathRuntimeError(
                f"FHIRPath function {self} expected a single-item collection, instead got a {len(collection)}-items collection."
            )
        environment = environment.copy()
        environment.set_contextual(
            "$this", collection._items[0] if collection else FHIRPathCollection()
        )

        criterion = self.criterion.evaluate(collection, environment)
        if len(criterion) > 1:
            raise FHIRPathRuntimeError(
                f"FHIRPath function {self} expected the criterion to evaluate to a single Boolean, instead got {len(criterion)} items."
            )
        if criterion:
            value = _primitive_value(criterion[0])
            value = value.value if isinstance(value, Boolean) else value
            # Singleton evaluation: a single non-Boolean item is true
            chosen = value is not False
        else:
            chosen = False

        if chosen:
            return self._result(self.true_result, collection, environment)
        return self._result(self.otherwise_result, collection, environment)


class FHIRTypeConversionFunction(FHIRPathFunction):
    """
    Abstract class definition for the category of type conversion FHIRPath functions.

    Subclasses implement `convert`, which returns the converted value or `None`
    when the item cannot be converted. `evaluate` handles the shared rules: an
    empty input gives an empty result, and more than one item is an error.
    """

    requires_value = True

    def validate_collection(self, collection: FHIRPathCollection):
        """
        Validates the input collection of a FHIRPath type conversion function.

        Args:
            collection (FHIRPathCollection): Collection to be validated.

        Raises:
            FHIRPathRuntimeError: If input collection has more than one item.
        """
        if len(collection) > 1:
            raise FHIRPathRuntimeError(
                f"FHIRPath function {self} expected a single-item collection, instead got a {len(collection)}-items collection."
            )

    def convert(
        self,
        value: Any,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> Any:
        raise NotImplementedError

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        self.validate_collection(collection)
        if not collection:
            return FHIRPathCollection()
        result = self.convert(collection[0], collection, environment)
        if result is None:
            return FHIRPathCollection()
        return FHIRPathCollection([FHIRPathCollectionItem.wrap(result)])


class FHIRConvertsToFunction(FHIRTypeConversionFunction):
    """
    Abstract class definition for the `convertsTo*()` functions: `true` if the
    matching `to*()` function gives a value, `false` otherwise.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        self.validate_collection(collection)
        if not collection:
            return FHIRPathCollection()
        result = self.convert(collection[0], collection, environment)
        return FHIRPathCollection([FHIRPathCollectionItem.wrap(result is not None)])


class _NoArgumentConversion(FHIRTypeConversionFunction):
    _converter: Callable[[Any], Any]

    def convert(self, value, collection, environment):
        return type(self)._converter(value)


class ToBoolean(_NoArgumentConversion):
    """
    A representation of the FHIRPath [`toBoolean()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#toboolean--boolean) function.

    Returns a single `Boolean` for a single input item that is:

    - a `Boolean`
    - an `Integer` equal to `1` (`true`) or `0` (`false`)
    - a `Decimal` equal to `1.0` (`true`) or `0.0` (`false`)
    - a `String` equal, ignoring case, to `'true'`, `'t'`, `'yes'`, `'y'`, `'1'`, `'1.0'`
      (`true`) or `'false'`, `'f'`, `'no'`, `'n'`, `'0'`, `'0.0'` (`false`)

    Any other item gives an empty result.
    """

    _converter = staticmethod(_to_boolean)


class ConvertsToBoolean(FHIRConvertsToFunction, ToBoolean):
    """
    A representation of the FHIRPath [`convertsToBoolean()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#convertstoboolean--boolean) function.

    Returns `true` if the single input item converts with `toBoolean()`, `false` otherwise.
    """


class ToInteger(_NoArgumentConversion):
    """
    A representation of the FHIRPath [`toInteger()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#tointeger--integer) function.

    Returns a single `Integer` for a single input item that is an `Integer` or a
    `Long` in the 32-bit range, a `String` matching `(\\+|-)?\\d+` in that range, or a
    `Boolean` (`true` is `1`, `false` is `0`). Any other item gives an empty result.
    """

    _converter = staticmethod(_to_integer)


class ConvertsToInteger(FHIRConvertsToFunction, ToInteger):
    """
    A representation of the FHIRPath [`convertsToInteger()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#convertstointeger--boolean) function.

    Returns `true` if the single input item converts with `toInteger()`, `false` otherwise.
    """


class ToLong(_NoArgumentConversion):
    """
    A representation of the FHIRPath [`toLong()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#tolong--long) function.

    Returns a single `Long` for a single input item that is an `Integer` or a
    `Long`, a `String` matching `(\\+|-)?\\d+` in the 64-bit range, or a `Boolean`
    (`true` is `1`, `false` is `0`). Any other item gives an empty result.
    """

    _converter = staticmethod(_to_long)


class ConvertsToLong(FHIRConvertsToFunction, ToLong):
    """
    A representation of the FHIRPath [`convertsToLong()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#convertstolong--boolean) function.

    Returns `true` if the single input item converts with `toLong()`, `false` otherwise.
    """


class ToDecimal(_NoArgumentConversion):
    """
    A representation of the FHIRPath [`toDecimal()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#todecimal--decimal) function.

    Returns a single `Decimal` for a single input item that is an `Integer`, a
    `Long` or a `Decimal`, a `String` matching `(\\+|-)?\\d+(\\.\\d+)?` (or a Long such
    as `'42L'`), or a `Boolean` (`true` is `1.0`, `false` is `0.0`). Any other item,
    or a value outside the FHIRPath Decimal range, gives an empty result.
    """

    _converter = staticmethod(_to_decimal)


class ConvertsToDecimal(FHIRConvertsToFunction, ToDecimal):
    """
    A representation of the FHIRPath [`convertsToDecimal()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#convertstodecimal--boolean) function.

    Returns `true` if the single input item converts with `toDecimal()`, `false` otherwise.
    """


class ToString(_NoArgumentConversion):
    """
    A representation of the FHIRPath [`toString()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#tostring--string) function.

    Returns the `String` representation of a single input item that is a `String`,
    `Boolean` (`true`/`false`), `Integer`, `Long` (`42`), `Decimal` (`3.14`),
    `Quantity` (`53 'km'`, or `4 days` for calendar durations), `Date`
    (`2020-01-01`), `DateTime` (`2020-01-01T10:00:00.000+10:00`) or `Time`
    (`10:30:00.000`). Dates and times keep their precision. Any other item gives an
    empty result.
    """

    _converter = staticmethod(_to_string)


class ConvertsToString(FHIRConvertsToFunction, ToString):
    """
    A representation of the FHIRPath [`convertsToString()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#convertstostring--boolean) function.

    Returns `true` if the single input item converts with `toString()`, `false` otherwise.
    """


class ToTime(_NoArgumentConversion):
    """
    A representation of the FHIRPath [`toTime()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#totime--time) function.

    Returns a single `Time` for a single input item that is a `Time`, or a `String`
    in the format `hh:mm:ss.fff(+|-)hh:mm`, where partial times (`'10:00'`) stay
    partial. Any other item gives an empty result.
    """

    _converter = staticmethod(_to_time)


class ConvertsToTime(FHIRConvertsToFunction, ToTime):
    """
    A representation of the FHIRPath [`convertsToTime()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#convertstotime--boolean) function.

    Returns `true` if the single input item converts with `toTime()`, `false` otherwise.
    """


class _FormattedTemporalConversion(FHIRTypeConversionFunction):
    """A conversion with an optional `format` template for String inputs."""

    _converter: Callable[[Any, str | None], Any]

    def __init__(self, format: str | FHIRPathNode | None = None):
        self.format = _argument_node(format)

    def convert(self, value, collection, environment):
        template = None
        if isinstance(_as_literal(value), String):
            # The format is ignored for inputs that are not strings
            template = _string_argument(
                self, self.format, collection, environment, "format"
            )
        return type(self)._converter(value, template)


class ToDate(_FormattedTemporalConversion):
    """
    A representation of the FHIRPath [`toDate()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#todateformat--string--date) function.

    Returns a single `Date` for a single input item that is a `Date`, a `DateTime`
    (its date components, without timezone conversion), or a `String` in the format
    `yyyy-MM-dd`, or in the given `format` template. Partial dates stay partial.
    Any other item gives an empty result.

    Args:
        format (str | FHIRPathNode | None): Format template for String inputs, using
            the FHIRPath date/time format codes.
    """

    _converter = staticmethod(_to_date)


class ConvertsToDate(FHIRConvertsToFunction, ToDate):
    """
    A representation of the FHIRPath [`convertsToDate()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#convertstodateformat--string--boolean) function.

    Returns `true` if the single input item converts with `toDate()`, `false` otherwise.
    """


class ToDateTime(_FormattedTemporalConversion):
    """
    A representation of the FHIRPath [`toDateTime()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#todatetimeformat--string--datetime) function.

    Returns a single `DateTime` for a single input item that is a `DateTime`, a
    `Date` (with empty time components), or a `String` in the format
    `yyyy-MM-ddThh:mm:ss.fff(+|-)hh:mm`, or in the given `format` template. Partial
    date/times stay partial. Any other item gives an empty result.

    Args:
        format (str | FHIRPathNode | None): Format template for String inputs, using
            the FHIRPath date/time format codes.
    """

    _converter = staticmethod(_to_datetime)


class ConvertsToDateTime(FHIRConvertsToFunction, ToDateTime):
    """
    A representation of the FHIRPath [`convertsToDateTime()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#convertstodatetimeformat--string--boolean) function.

    Returns `true` if the single input item converts with `toDateTime()`, `false` otherwise.
    """


class ToQuantity(FHIRTypeConversionFunction):
    """
    A representation of the FHIRPath [`toQuantity()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#toquantityunit--string--quantity) function.

    Returns a single `Quantity` for a single input item that is:

    - an `Integer`, `Long` or `Decimal`, with the UCUM default unit `'1'`
    - a `Quantity`
    - a `String` matching `(\\+|-)?\\d+(\\.\\d+)?\\s*('<unit>'|<calendar duration>)?`,
      with unit `'1'` when it has none
    - a `Boolean`, where `true` is `1.0 '1'` and `false` is `0.0 '1'`

    If `unit` is given, the quantity is converted to it, and an empty result is
    returned when the units are not commensurable. Any other item gives an empty
    result.

    Args:
        unit (str | FHIRPathNode | None): UCUM code or calendar duration keyword to convert to.
    """

    def __init__(self, unit: str | FHIRPathNode | None = None):
        self.unit = _argument_node(unit)

    def convert(self, value, collection, environment):
        unit = _string_argument(self, self.unit, collection, environment, "unit")
        return _to_quantity(value, unit)


class ConvertsToQuantity(FHIRConvertsToFunction, ToQuantity):
    """
    A representation of the FHIRPath [`convertsToQuantity()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#convertstoquantityunit--string--boolean) function.

    Returns `true` if the single input item converts with `toQuantity()` (to `unit`,
    if given), `false` otherwise.
    """
