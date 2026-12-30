__all__ = [
    "CALENDAR_DURATIONS",
    "format_decimal",
    "TypePrecisionError",
    "FHIRPathLiteral",
    "FHIRPathLiteralType",
    "Boolean",
    "String",
    "Integer",
    "Long",
    "Decimal",
    "Quantity",
    "Date",
    "Time",
    "DateTime",
    "ureg",
]

import math
import operator
import re
import warnings
from abc import ABC, abstractmethod
from calendar import monthrange
from copy import copy
from dataclasses import dataclass
from decimal import Decimal as PythonDecimal, DefaultContext, InvalidOperation, localcontext
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import ClassVar, Optional, Union, Any, TYPE_CHECKING
from pint import UnitRegistry, Quantity as PintQuantity
from pint.errors import PintError, UndefinedUnitError
from fhircraft.exceptions import (
    FHIRPathIncompatibleUnitsError,
    FHIRPathRuntimeError,
    FHIRPathWarning,
)

if TYPE_CHECKING:
    from fhircraft.fhir.resources.datatypes.R4.complex.quantity import (
        Quantity as R4_Quantity,
    )
    from fhircraft.fhir.resources.datatypes.R4B.complex.quantity import (
        Quantity as R4B_Quantity,
    )
    from fhircraft.fhir.resources.datatypes.R5.complex.quantity import (
        Quantity as R5_Quantity,
    )

# Load the Pint unit registry with UCUM definitions
ureg = UnitRegistry(autoconvert_offset_to_baseunit=True)
ureg.load_definitions(Path(__file__).resolve().parent / "ucum_to_pint.txt")


def _parse_timezone_offset(offset: str | None) -> tuple[Optional[int], Optional[int]]:
    if offset is None:
        return None, None
    if offset == "Z":
        return 0, 0

    sign = -1 if offset[0] == "-" else 1
    hours, minutes = (int(part) for part in offset[1:].split(":"))
    total_minutes = sign * (hours * 60 + minutes)
    return total_minutes // 60, total_minutes % 60


def _compare_precisions(
    left: tuple[Any, ...], right: tuple[Any, ...], type_name: str
) -> int:
    """Compare temporal components precision by precision, from the coarsest.

    Follows the FHIRPath rules for date/time comparison: the first component
    that differs decides the result; when both values stop at the same
    precision they are equal; when only one value has a component, the result
    is unknown and `TypePrecisionError` is raised.

    Returns:
        -1, 0 or 1 when the left value is less than, equal to or greater than
        the right one.
    """
    for left_part, right_part in zip(left, right):
        if left_part is None and right_part is None:
            return 0
        if left_part is None or right_part is None:
            raise TypePrecisionError(
                f"Comparison cannot be performed between {type_name} values "
                "with different levels of precision"
            )
        if left_part != right_part:
            return -1 if left_part < right_part else 1
    return 0


def _utc_clock_parts(
    year: int,
    month: int,
    day: int,
    hour: int,
    minute: Optional[int],
    second: Optional[float],
    hour_shift: int,
    minute_shift: int,
) -> tuple[int, int, int, int, Optional[int], Optional[float]]:
    """Shift date and clock components to UTC, keeping their precision."""
    whole_second = int(second) if second is not None else 0
    shifted = datetime(
        year, month, day, hour, minute or 0, whole_second
    ) - timedelta(hours=hour_shift, minutes=minute_shift)
    return (
        shifted.year,
        shifted.month,
        shifted.day,
        shifted.hour,
        shifted.minute if minute is not None else None,
        # Offsets are whole minutes, so the seconds (and fraction) are unchanged.
        second,
    )


def _fraction_digits(fractional_second: str | None) -> int:
    """Number of fractional-second digits given, capped at millisecond precision."""
    return min(len(fractional_second), 3) if fractional_second else 0


#: Calendar duration keywords, singular and plural, mapped to their singular form.
CALENDAR_DURATIONS = {
    f"{keyword}{suffix}": keyword
    for keyword in (
        "year",
        "month",
        "week",
        "day",
        "hour",
        "minute",
        "second",
        "millisecond",
    )
    for suffix in ("", "s")
}

#: UCUM years and months, the definite durations above weeks.
_UCUM_YEARS_AND_MONTHS = frozenset(
    {"a", "a_t", "a_j", "a_g", "mo", "mo_s", "mo_j", "mo_g"}
)


def _is_calendar_vs_long_definite_duration(left: str, right: str) -> bool:
    """Whether a calendar duration and a UCUM unit are uncomparable for their length.

    Calendar durations and definite (UCUM) durations above days and weeks cannot
    be compared: `1 year = 1 'a'` is empty, while `1 week = 1 'wk'` is true.
    """
    left_calendar = CALENDAR_DURATIONS.get(left)
    right_calendar = CALENDAR_DURATIONS.get(right)
    if (left_calendar is None) == (right_calendar is None):
        return False
    calendar, ucum = (left_calendar, right) if left_calendar else (right_calendar, left)
    return calendar in ("year", "month") or ucum in _UCUM_YEARS_AND_MONTHS


def format_decimal(value: Any) -> str:
    """A decimal in the FHIRPath `(-)?#0.0#` string format, keeping its precision.

    Values whose exponent is beyond the FHIRPath Decimal range (e.g. `1E+999999999`)
    keep their exponent notation.
    """
    if isinstance(value, float):
        value = PythonDecimal(repr(value))
    value = PythonDecimal(value)
    if not value.is_finite():
        return str(value)
    if (value and abs(value.adjusted()) > 28) or abs(value.as_tuple().exponent) > 28:  # type: ignore[arg-type]
        return str(value)
    return format(value, "f")


def _format_number(value: Any) -> str:
    if isinstance(value, int) and not isinstance(value, bool):
        return str(int(value))
    return format_decimal(value)


def _format_date(year: int, month: Optional[int], day: Optional[int]) -> str:
    text = f"{year:04d}"
    if month is not None:
        text += f"-{month:02d}"
        if day is not None:
            text += f"-{day:02d}"
    return text


def _format_clock(
    hour: int,
    minute: Optional[int],
    second: Optional[float],
    fraction_digits: int,
    hour_shift: Optional[int],
    minute_shift: Optional[int],
) -> str:
    """`hh:mm:ss.fff(+|-)hh:mm`, to the precision of the value."""
    text = f"{hour:02d}"
    if minute is not None:
        text += f":{minute:02d}"
        if second is not None:
            whole, milliseconds = divmod(round(second * 1000), 1000)
            text += f":{whole:02d}"
            if fraction_digits:
                text += "." + f"{milliseconds:03d}"[:fraction_digits]
    if hour_shift is not None and minute_shift is not None:
        total = hour_shift * 60 + minute_shift
        if total == 0:
            text += "Z"
        else:
            hours, minutes = divmod(abs(total), 60)
            text += f"{'-' if total < 0 else '+'}{hours:02d}:{minutes:02d}"
    return text


class TypePrecisionError(TypeError):
    pass


class FHIRPathLiteral(ABC):
    @abstractmethod
    def to_python(self) -> Any:
        """Return the Python value represented by this literal."""

    def __str__(self) -> str:
        return str(self.to_python())


FHIRPathLiteralType = FHIRPathLiteral


@dataclass(frozen=True, eq=False)
class Boolean(FHIRPathLiteral):
    value: bool

    def to_python(self) -> bool:
        return self.value

    def __bool__(self) -> bool:
        return self.value

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Boolean):
            return self.value == other.value
        return self.value == other

    def __hash__(self) -> int:
        return hash(self.value)

    def __str__(self) -> str:
        return "true" if self.value else "false"


class String(str, FHIRPathLiteral):
    def to_python(self) -> str:
        return str(self)


class Integer(int, FHIRPathLiteral):
    def to_python(self) -> int:
        return int(self)


class Long(int, FHIRPathLiteral):
    def to_python(self) -> int:
        return int(self)


class Decimal(PythonDecimal, FHIRPathLiteral):
    """
    FHIRPath `Decimal`, backed by Python's arbitrary-precision `decimal.Decimal`.

    Per the FHIRPath specification, implementations must support at least 28 digits
    of precision with a step of 1e-8, so values must be finite and their magnitude
    must stay below `MAX_ABS_VALUE` (10**28). Python `float` operands are converted
    through their shortest string representation to avoid binary rounding artefacts.
    """

    MAX_ABS_VALUE: ClassVar[PythonDecimal] = PythonDecimal(10) ** 28
    #: The greatest number of decimal places a Decimal is computed to.
    MAX_PRECISION: ClassVar[int] = 28
    #: The least adjusted exponent of a non-zero Decimal that arithmetic is carried
    #: out on: that of Python's default decimal context, below which values are
    #: subnormal (`1E-999999999`).
    MIN_ADJUSTED_EXPONENT: ClassVar[int] = DefaultContext.Emin
    STEP: ClassVar[PythonDecimal] = PythonDecimal("1e-8")

    def __new__(cls, value: Any = "0") -> "Decimal":
        if isinstance(value, bool):
            raise FHIRPathRuntimeError("A Decimal cannot be created from a boolean.")
        try:
            if isinstance(value, float):
                value = repr(value)
            instance = super().__new__(cls, value)
        except (InvalidOperation, ValueError, TypeError) as e:
            raise FHIRPathRuntimeError(f"Invalid value {value!r} for Decimal type") from e
        cls._check_limits(instance)
        return instance

    @classmethod
    def in_range(cls, value: PythonDecimal) -> bool:
        """
        Whether *value* lies in the range of FHIRPath Decimals that arithmetic is
        carried out on: finite, |value| < `MAX_ABS_VALUE`, and zero or with an
        adjusted exponent of at least `MIN_ADJUSTED_EXPONENT`.
        """
        return (
            value.is_finite()
            and value.copy_abs() < cls.MAX_ABS_VALUE
            and (not value or value.adjusted() >= cls.MIN_ADJUSTED_EXPONENT)
        )

    @classmethod
    def from_data(cls, value: PythonDecimal) -> "Decimal":
        """
        A Decimal for a finite value read from data, which may lie beyond the
        FHIRPath Decimal range (`1E+999999999`). Such a value can be compared, but
        arithmetic on it gives an empty result.
        """
        if not value.is_finite():
            raise FHIRPathRuntimeError(f"Decimal value must be finite, got {value}")
        return PythonDecimal.__new__(cls, value)

    @classmethod
    def _check_limits(cls, value: PythonDecimal) -> None:
        if not value.is_finite():
            raise FHIRPathRuntimeError(f"Decimal value must be finite, got {value}")
        if value.copy_abs() >= cls.MAX_ABS_VALUE:
            raise FHIRPathRuntimeError(
                f"Decimal value {value} exceeds the supported range (|value| < 10**28)"
            )

    @staticmethod
    def _coerce(other: Any) -> Any:
        if isinstance(other, float):
            return PythonDecimal(repr(other)) if other == other and other not in (
                float("inf"),
                float("-inf"),
            ) else other
        return other

    def to_python(self) -> PythonDecimal:
        return PythonDecimal(self)

    def __str__(self) -> str:
        return format_decimal(self)

    def __repr__(self) -> str:
        return f"Decimal('{format(self, 'f')}')"

    def __eq__(self, other: object) -> bool:
        return PythonDecimal.__eq__(self, self._coerce(other))

    def __ne__(self, other: object) -> bool:
        return not self.__eq__(other)

    def __hash__(self) -> int:
        return PythonDecimal.__hash__(self)

    def __lt__(self, other):
        return PythonDecimal.__lt__(self, self._coerce(other))

    def __le__(self, other):
        return PythonDecimal.__le__(self, self._coerce(other))

    def __gt__(self, other):
        return PythonDecimal.__gt__(self, self._coerce(other))

    def __ge__(self, other):
        return PythonDecimal.__ge__(self, self._coerce(other))


def _wrap_decimal_operation(name: str):
    base_method = getattr(PythonDecimal, name)

    # The operation runs on plain Python decimals. Where Python lacks the C
    # `_decimal` extension, `decimal` is written in Python and its operations call
    # each other on their operands (`a - b` is `a.__add__(-b, context=...)`), which
    # must not reach the methods of this class.
    def plain(value: Any) -> Any:
        value = Decimal._coerce(value)
        return PythonDecimal(value) if isinstance(value, Decimal) else value

    def method(self, *args, **kwargs):
        result = base_method(plain(self), *map(plain, args), **kwargs)
        if result is NotImplemented:
            return result
        if isinstance(result, PythonDecimal):
            return Decimal(result)
        if isinstance(result, tuple):  # divmod
            return tuple(Decimal(item) for item in result)
        return result

    method.__name__ = name
    return method


for _name in (
    "__add__",
    "__radd__",
    "__sub__",
    "__rsub__",
    "__mul__",
    "__rmul__",
    "__truediv__",
    "__rtruediv__",
    "__floordiv__",
    "__rfloordiv__",
    "__mod__",
    "__rmod__",
    "__divmod__",
    "__rdivmod__",
    "__pow__",
    "__rpow__",
    "__neg__",
    "__pos__",
    "__abs__",
):
    setattr(Decimal, _name, _wrap_decimal_operation(_name))
del _name


def _is_infinite(amount: Any) -> bool:
    """Whether a quantity's *amount* is an infinite float, as a FHIR Quantity whose
    value is beyond the float range (`1e999999999`) gets."""
    return isinstance(amount, float) and not math.isfinite(amount)


def _as_decimal(value: int | float | PythonDecimal) -> PythonDecimal:
    return PythonDecimal(repr(value) if isinstance(value, float) else value)


def _decimal_places(value: PythonDecimal) -> int:
    # Counted from the digits, without trailing zeros: `normalize()` would overflow
    # on `1E+999999999`.
    _, digits, exponent = value.as_tuple()
    if not isinstance(exponent, int) or not any(digits):
        return 0
    trailing_zeros = len(digits) - len("".join(map(str, digits)).rstrip("0"))
    return max(0, -(exponent + trailing_zeros))


def _round_to(value: PythonDecimal, places: int) -> PythonDecimal:
    _, digits, exponent = value.as_tuple()
    # Rounding keeps a value without digits beyond `places` as it is; so
    # `1E+999999999` is never expanded to its billion integer digits.
    if not isinstance(exponent, int) or exponent >= -places:
        return value
    with localcontext() as context:
        context.prec = max(context.prec, len(digits) + 1)
        return round(value, places)


def numbers_equivalent(
    left: int | float | PythonDecimal, right: int | float | PythonDecimal
) -> bool:
    """Whether two numbers are equivalent (`~`): equal once both are rounded to the
    decimal places of the less precise one (`1.2 ~ 1.23` is true)."""
    left_decimal, right_decimal = _as_decimal(left), _as_decimal(right)
    places = min(_decimal_places(left_decimal), _decimal_places(right_decimal))
    return _round_to(left_decimal, places) == _round_to(right_decimal, places)


@dataclass
class Quantity(FHIRPathLiteral):
    """A FHIRPath quantity.

    Attributes:
        value: The amount.
        unit: The UCUM unit or calendar duration keyword, or, when `coded` is
            false, the free unit text of a FHIR Quantity without a UCUM code
            (`None` for a FHIR Quantity without any unit).
        coded: Whether `unit` is a UCUM unit or calendar duration keyword. A
            unit text is only compatible with the identically spelled unit.
    """

    value: Union[int, float]
    unit: Optional[str]
    coded: bool = True

    @staticmethod
    def _ucum_unit_power(unit_str: str) -> tuple[str, int]:
        match = re.fullmatch(r"([A-Za-z_]+?)([+-]?\d+)?", unit_str)
        if match is None:
            return unit_str, 1

        base_unit, power = match.groups()
        if power is None:
            return base_unit, 1

        try:
            ureg.parse_units(base_unit)
        except UndefinedUnitError:
            return unit_str, 1
        return base_unit, int(power)

    @classmethod
    def _multiply_units(cls, left: str, right: str) -> str:
        left_base, left_power = cls._ucum_unit_power(left)
        right_base, right_power = cls._ucum_unit_power(right)
        if left_base == right_base and re.fullmatch(r"[A-Za-z_]+", left_base):
            power = left_power + right_power
            return f"{left_base}{power}" if power else "1"
        return f"{left}*{right}"

    @classmethod
    def is_quantity(cls, instance: Any) -> bool:
        from fhircraft.fhir.resources.datatypes.R4.complex.quantity import (
            Quantity as R4_Quantity,
        )
        from fhircraft.fhir.resources.datatypes.R4B.complex.quantity import (
            Quantity as R4B_Quantity,
        )
        from fhircraft.fhir.resources.datatypes.R5.complex.quantity import (
            Quantity as R5_Quantity,
        )

        return isinstance(instance, (cls, R4_Quantity, R4B_Quantity, R5_Quantity))

    @classmethod
    def parse_quantity(
        cls,
        instance: Union[
            "Quantity", "R4_Quantity", "R4B_Quantity", "R5_Quantity", int, float
        ],
    ) -> "Quantity":
        from fhircraft.fhir.resources.datatypes.R4.complex.quantity import (
            Quantity as R4_Quantity,
        )
        from fhircraft.fhir.resources.datatypes.R4B.complex.quantity import (
            Quantity as R4B_Quantity,
        )
        from fhircraft.fhir.resources.datatypes.R5.complex.quantity import (
            Quantity as R5_Quantity,
        )

        if isinstance(instance, Quantity):
            return instance
        elif isinstance(instance, (R4_Quantity, R4B_Quantity, R5_Quantity)):
            if instance.system not in (None, "http://unitsofmeasure.org"):
                warnings.warn(
                    f"Quantity with non-UCUM system '{instance.system}' may not be parsed correctly.",
                    FHIRPathWarning,
                )
            if not instance.value:
                raise FHIRPathRuntimeError("Quantity value is required")
            return cls(
                value=float(str(instance.value)),
                unit=str(instance.code or instance.unit),
            )
        elif isinstance(instance, (int, float, PythonDecimal)):
            return cls(value=float(instance) if isinstance(instance, PythonDecimal) else instance, unit="")
        else:
            raise FHIRPathRuntimeError(
                "Input must be a FHIRPath Quantity or FHIR Quantity type."
            )

    @staticmethod
    def clean_unit_string(unit_str: str) -> str:
        # UCUM square brackets not supported by Pint; replace with nothing
        unit_str = unit_str.replace("[", "").replace("]", "")
        # UCUM single-quotes not supported by Pint; replace with underscores
        unit_str = unit_str.replace("'", "_")
        # UCUM curly braces not supported by Pint; replace with nothing
        unit_str = re.sub(r"\{.*?\}", "_1", unit_str)

        def replace_power(match: re.Match[str]) -> str:
            base_unit, power = match.groups()
            try:
                ureg.parse_units(base_unit)
            except UndefinedUnitError:
                return match.group()
            return f"{base_unit}**{power}"

        return re.sub(
            r"(?<![A-Za-z0-9_])([A-Za-z_]+?)([+-]?\d+)(?=$|[*/.)])",
            replace_power,
            unit_str,
        )

    @property
    def registry_unit(self) -> PintQuantity:
        _unit = self.unit or ""
        _unit = self.clean_unit_string(_unit)
        return ureg(_unit)

    def convert_to(self, target_unit: str) -> "Quantity":
        target_unit_clean = self.clean_unit_string(target_unit)
        try:
            converted = (self.value * self.registry_unit).to(target_unit_clean)
            return Quantity(value=converted.magnitude, unit=target_unit)  # type: ignore
        except Exception as e:
            raise FHIRPathIncompatibleUnitsError(
                f"Cannot convert from {self.unit} to {target_unit}: {str(e)}"
            ) from e

    def _has_same_unit(self, other: "Quantity") -> bool:
        """Whether both units are spelled the same.

        A unit text matches a UCUM unit with the same spelling, but a quantity
        without any unit text only matches another one without a unit.
        """
        if self.unit:
            return self.unit == other.unit
        return not other.unit and self.coded == other.coded

    def is_compatible_with(self, unit: "Quantity") -> bool:
        if self._has_same_unit(unit):
            return True
        if not (self.coded and unit.coded):
            return False
        try:
            return self.registry_unit.is_compatible_with(unit.registry_unit)
        except PintError:
            # A unit outside the registry is comparable with no other unit.
            return False

    def is_comparable_with(self, other: "Quantity") -> bool:
        """Whether equality and ordering can relate this quantity to *other*.

        Beyond compatible units, calendar durations and UCUM durations above
        days and weeks are uncomparable (`1 year = 1 'a'` is empty), although
        they are equivalent (`1 year ~ 1 'a'` is true).
        """
        return self.is_compatible_with(other) and (
            self._has_same_unit(other)
            or not _is_calendar_vs_long_definite_duration(
                self.unit or "", other.unit or ""
            )
        )

    def is_equivalent_to(self, other: "Quantity") -> bool:
        """Whether this quantity is equivalent (`~`) to *other*.

        The amounts are compared in the coarser of both units, rounded to the
        precision of the less precise one, as numbers are (`4 'g' ~ 4040 'mg'`).

        Raises:
            FHIRPathIncompatibleUnitsError: If the units are incompatible.
        """
        if not self.is_compatible_with(other):
            raise FHIRPathIncompatibleUnitsError(
                f"Cannot compare quantities with incompatible units: {self.unit} and {other.unit}"
            )
        if self._has_same_unit(other):
            return numbers_equivalent(self.value, other.value)
        if _is_infinite(self.value) or _is_infinite(other.value):
            raise FHIRPathIncompatibleUnitsError(
                f"Cannot convert {self} to compare it with {other}"
            )
        coarse, fine = self, other
        if (1 * fine.registry_unit).to(coarse.registry_unit).magnitude > 1:
            coarse, fine = fine, coarse
        converted = (fine.value * fine.registry_unit).to(coarse.registry_unit).magnitude
        # Fifteen significant digits drop the noise of the unit conversion factor.
        return numbers_equivalent(coarse.value, PythonDecimal(format(converted, ".15g")))

    def __comparison__(self, other, op) -> bool:
        if isinstance(other, PythonDecimal):
            other = float(other)
        if isinstance(other, Quantity):
            if not self.is_comparable_with(other):
                raise FHIRPathIncompatibleUnitsError(
                    f"Cannot perform logical comparisons between incompatible units: {self.unit} and {other.unit}"
                )
            if self._has_same_unit(other):
                return op(self.value, other.value)
            if _is_infinite(self.value) or _is_infinite(other.value):
                # An amount beyond the range of numbers (`1E+999999999 'kg'`) has
                # no value in other units.
                raise FHIRPathIncompatibleUnitsError(
                    f"Cannot convert {self} to compare it with {other}"
                )
            return op(
                self.value * self.registry_unit, other.value * other.registry_unit
            )
        elif isinstance(other, (int, float)) and not self.unit:
            return op(self.value, other)
        else:
            raise TypeError("Comparisons only supported between Quantity objects")

    def __math__(self, other, op) -> PintQuantity:
        if isinstance(other, PythonDecimal):
            other = float(other)
        if isinstance(other, Quantity):
            return op(
                self.value * self.registry_unit, other.value * other.registry_unit
            )
        elif isinstance(other, (int, float)) and not self.unit:
            return op(self.value, other)
        else:
            raise TypeError(f"Operations with {type(other)} not supported")

    def __abs__(self):
        return Quantity(abs(self.value), self.unit)

    def __eq__(self, other):
        if isinstance(other, Quantity):
            return self.__comparison__(other, operator.eq)
        else:
            return False

    def __lt__(self, other):
        return self.__comparison__(other, operator.lt)

    def __rlt__(self, other):
        return self.__comparison__(other, operator.lt)

    def __le__(self, other):
        return self.__comparison__(other, operator.le)

    def __rle__(self, other):
        return self.__comparison__(other, operator.le)

    def __gt__(self, other):
        return self.__comparison__(other, operator.gt)

    def __rgt__(self, other):
        return self.__comparison__(other, operator.gt)

    def __ge__(self, other):
        return self.__comparison__(other, operator.ge)

    def __rge__(self, other):
        return self.__comparison__(other, operator.ge)

    def __radd__(self, other):
        if not self.is_compatible_with(other):
            raise FHIRPathIncompatibleUnitsError(
                f"Cannot perform additions between incompatible units: {self.unit} and {other.unit}"
            )
        result = self.__math__(other, operator.add)
        return Quantity(
            value=result.to(self.registry_unit).magnitude,
            unit=self.unit,
        )

    def __add__(self, other):
        if not self.is_compatible_with(other):
            raise FHIRPathIncompatibleUnitsError(
                f"Cannot perform additions between incompatible units: {self.unit} and {other.unit}"
            )
        result = self.__math__(other, operator.add)
        return Quantity(
            value=result.to(self.registry_unit).magnitude,
            unit=self.unit,
        )

    def __sub__(self, other):
        if not self.is_compatible_with(other):
            raise FHIRPathIncompatibleUnitsError(
                f"Cannot perform subtractions between incompatible units: {self.unit} and {other.unit}"
            )
        result = self.__math__(other, operator.sub)
        return Quantity(
            value=result.to(self.registry_unit).magnitude,
            unit=self.unit,
        )

    def __rsub__(self, other):
        if not self.is_compatible_with(other):
            raise FHIRPathIncompatibleUnitsError(
                f"Cannot perform subtractions between incompatible units: {self.unit} and {other.unit}"
            )
        result = self.__math__(other, operator.sub)
        return Quantity(
            value=result.to(self.registry_unit).magnitude,
            unit=self.unit,
        )

    def __mul__(self, other):
        result = self.__math__(other, operator.mul)
        return Quantity(
            value=result.magnitude,
            unit=self._multiply_units(self.unit or "", other.unit or ""),
        )

    def __rmul__(self, other):
        result = self.__math__(other, operator.mul)
        return Quantity(
            value=result.magnitude,
            unit=self._multiply_units(self.unit or "", other.unit or ""),
        )

    def __rfloordiv__(self, other):
        result = self.__math__(other, operator.floordiv)
        return Quantity(
            value=result.magnitude,
            unit=f"{self.unit}/{other.unit}" if self.unit != other.unit else "",
        )

    def __floordiv__(self, other):
        result = self.__math__(other, operator.floordiv)
        return Quantity(
            value=result.magnitude,
            unit=f"{self.unit}/{other.unit}" if self.unit != other.unit else "",
        )

    def __truediv__(self, other):
        result = self.__math__(other, operator.truediv)
        return Quantity(
            value=result.magnitude,
            unit=f"{self.unit}/{other.unit}" if self.unit != other.unit else "",
        )

    def __rtruediv__(self, other):
        result = self.__math__(other, operator.truediv)
        return Quantity(
            value=result.magnitude,
            unit=f"{self.unit}/{other.unit}" if self.unit != other.unit else "",
        )

    def __repr__(self):
        return f"Quantity({self.value}, '{self.unit}')"

    def __str__(self) -> str:
        """`53 'km'` for UCUM units, `4 days` for calendar durations."""
        unit = self.unit or "1"
        unit_text = unit if unit in CALENDAR_DURATIONS else f"'{unit}'"
        return f"{_format_number(self.value)} {unit_text}"

    def to_python(self) -> "Quantity":
        return self


_DATE_TIME_UNITS = {
    "year": "year",
    "years": "year",
    "month": "month",
    "months": "month",
    "week": "week",
    "weeks": "week",
    "wk": "week",
    "day": "day",
    "days": "day",
    "d": "day",
    "hour": "hour",
    "hours": "hour",
    "h": "hour",
    "minute": "minute",
    "minutes": "minute",
    "min": "minute",
    "second": "second",
    "seconds": "second",
    "s": "second",
    "millisecond": "millisecond",
    "milliseconds": "millisecond",
    "ms": "millisecond",
}

_UNIT_ORDER = {
    "year": 0,
    "month": 1,
    "week": 2,
    "day": 2,
    "hour": 3,
    "minute": 4,
    "second": 5,
    "millisecond": 6,
}

_UNIT_DAYS = {
    "year": 365.25,
    "month": 365.25 / 12,
    "week": 7,
    "day": 1,
    "hour": 1 / 24,
    "minute": 1 / 1440,
    "second": 1 / 86400,
    "millisecond": 1 / 86400000,
}


def _add_months(value: date | datetime, months: int) -> date | datetime:
    month_index = value.month - 1 + months
    year, month_index = divmod(month_index, 12)
    year += value.year
    month = month_index + 1
    day = min(value.day, monthrange(year, month)[1])
    return value.replace(year=year, month=month, day=day)


def _add_time_quantity(
    value: "Date | DateTime | Time", quantity: Quantity, direction: int
) -> "Date | DateTime | Time | None":
    """
    *value* shifted by the time-valued *quantity* (`direction` 1 adds, -1 subtracts),
    or `None` when the result lies beyond the range of dates and times, as for
    `@2020-01-01 + 1E+999999999 'd'`.
    """
    if _is_infinite(quantity.value):
        return None
    try:
        return _shift_time_value(value, quantity, direction)
    except (OverflowError, ValueError):
        return None


def _duration(amount: Any, unit: str) -> timedelta:
    """A duration of *amount* units (`week` to `millisecond`); `timedelta` takes no
    `Decimal`, so a decimal amount (`0.1 's'`) is passed as a float."""
    if isinstance(amount, PythonDecimal):
        amount = float(amount)
    return timedelta(**{f"{unit}s": amount})


def _shift_time_value(
    value: "Date | DateTime | Time", quantity: Quantity, direction: int
) -> "Date | DateTime | Time":
    unit_name = quantity.unit or ""
    unit = _DATE_TIME_UNITS.get(unit_name)
    if unit is None:
        raise FHIRPathIncompatibleUnitsError(
            f"Unsupported date/time arithmetic unit '{unit_name}'."
        )

    if isinstance(value, Date):
        supported_units = {"year", "month", "week", "day"}
    elif isinstance(value, DateTime):
        supported_units = set(_DATE_TIME_UNITS.values())
    else:
        supported_units = {"hour", "minute", "second", "millisecond"}
    if unit not in supported_units:
        raise FHIRPathIncompatibleUnitsError(
            f"Unit '{unit_name}' is not supported for {type(value).__name__} arithmetic."
        )

    amount = quantity.value * direction
    if isinstance(value, Date):
        target_unit = (
            "day"
            if value.day is not None
            else "month" if value.month is not None else "year"
        )
    elif isinstance(value, DateTime):
        target_unit = next(
            unit_name
            for attribute, unit_name in (
                ("second", "second"),
                ("minute", "minute"),
                ("hour", "hour"),
                ("day", "day"),
                ("month", "month"),
                ("year", "year"),
            )
            if getattr(value, attribute) is not None
        )
    else:
        target_unit = (
            "second"
            if value.second is not None
            else "minute" if value.minute is not None else "hour"
        )

    if unit not in {"second", "millisecond"}:
        if amount != int(amount):
            warnings.warn(
                "The fractional portion of a date/time arithmetic quantity is ignored "
                "unless the unit is seconds or milliseconds.",
                FHIRPathWarning,
                stacklevel=4,
            )
        amount = int(amount)
    if _UNIT_ORDER[unit] > _UNIT_ORDER[target_unit]:
        amount = float(amount) * _UNIT_DAYS[unit] / _UNIT_DAYS[target_unit]
        unit = target_unit
        if unit not in {"second", "millisecond"} and amount != int(amount):
            warnings.warn(
                "The fractional portion of a date/time arithmetic quantity is ignored "
                "unless the unit is seconds or milliseconds.",
                FHIRPathWarning,
                stacklevel=4,
            )
            amount = int(amount)

    if isinstance(value, Date):
        current = date(value.year, value.month or 1, value.day or 1)
        if unit == "year":
            year = current.year + int(amount)
            result = current.replace(
                year=year,
                day=min(
                    current.day,
                    monthrange(year, current.month)[1],
                ),
            )
        elif unit == "month":
            result = _add_months(current, int(amount))
        else:
            result = current + timedelta(days=amount * (7 if unit == "week" else 1))
        output = copy(value)
        output.year = result.year
        if value.month is not None:
            output.month = result.month
        if value.day is not None:
            output.day = result.day
        return output

    if isinstance(value, DateTime):
        current = value.to_datetime()
        if unit == "year":
            year = current.year + int(amount)
            result = current.replace(
                year=year, day=min(current.day, monthrange(year, current.month)[1])
            )
        elif unit == "month":
            result = _add_months(current, int(amount))
        else:
            result = current + _duration(amount, unit)
        output = copy(value)
        output.year = result.year
        if value.month is not None:
            output.month = result.month
        if value.day is not None:
            output.day = result.day
        if isinstance(result, datetime):
            if value.hour is not None:
                output.hour = result.hour
            if value.minute is not None:
                output.minute = result.minute
            if value.second is not None:
                output.second = result.second + result.microsecond / 1_000_000
        return output

    current_time = value.to_time()
    current = datetime.combine(date(2000, 1, 1), current_time)
    result_time = (current + _duration(amount, unit)).time()
    output = copy(value)
    output.hour = result_time.hour
    if value.minute is not None:
        output.minute = result_time.minute
    if value.second is not None:
        output.second = result_time.second + result_time.microsecond / 1_000_000
    return output


@dataclass
class Date(FHIRPathLiteral):
    year: int
    month: Optional[int]
    day: Optional[int]

    def __init__(self, valuestring=None, value_date=None, **kwargs):
        if valuestring:
            match = re.match(r"\@(\d{4})(?:-(\d{2})(?:-(\d{2}))?)?", valuestring)
            if match:
                groups = match.groups()
                self.year, self.month, self.day = [  # type: ignore
                    int(group) if group else None
                    for group in list(groups) + [None for _ in range(3 - len(groups))]
                ]
            else:
                raise FHIRPathRuntimeError(
                    f'Invalid string format "{valuestring}" for Date type'
                )
        elif value_date:
            self.year = value_date.year
            self.month = value_date.month
            self.day = value_date.day
        if kwargs:
            for key, value in kwargs.items():
                setattr(self, key, value)

    def to_date(self):
        return date(self.year, self.month or 1, self.day or 1)

    def __str__(self) -> str:
        """`yyyy-MM-dd`, to the precision of the value."""
        return _format_date(self.year, self.month, self.day)

    def _precision_parts(self) -> tuple[Optional[int], ...]:
        return (self.year, self.month, self.day)

    def __comparison__(self, other, op) -> bool:
        """Apply `op` to the precision-wise comparison of two dates.

        Raises:
            TypePrecisionError: If the result depends on a component that only
                one of the dates has.
        """
        if isinstance(other, date) and not isinstance(other, datetime):
            # A native date is compared with this one's missing components padded.
            return op(self.to_date(), other)
        if not isinstance(other, Date):
            raise TypeError("Comparisons only supported between Date or date objects")
        order = _compare_precisions(
            self._precision_parts(), other._precision_parts(), "Date"
        )
        return op(order, 0)

    def __lt__(self, other):
        return self.__comparison__(other, operator.lt)

    def __le__(self, other):
        return self.__comparison__(other, operator.le)

    def __gt__(self, other):
        return self.__comparison__(other, operator.gt)

    def __ge__(self, other):
        return self.__comparison__(other, operator.ge)

    def __eq__(self, other):
        return self.__comparison__(other, operator.eq)

    def __ne__(self, other):
        return self.__comparison__(other, operator.ne)

    def __add__(self, other):
        if not Quantity.is_quantity(other):
            return NotImplemented
        return _add_time_quantity(self, Quantity.parse_quantity(other), 1)

    def __sub__(self, other):
        if not Quantity.is_quantity(other):
            return NotImplemented
        return _add_time_quantity(self, Quantity.parse_quantity(other), -1)

    def to_python(self) -> "Date":
        return self


@dataclass
class Time(FHIRPathLiteral):
    hour: int
    minute: Optional[int]
    second: Optional[float]
    hour_shift: Optional[int]
    minute_shift: Optional[int]
    fraction_digits: int = 0  # fractional-second digits given (milliseconds at most)

    def __init__(
        self, valuestring: str | None = None, value_time: time | None = None, **kwargs
    ):
        if valuestring:
            match = re.match(
                r"\@T(\d{2})(?:\:(\d{2})(?:\:(\d{2})(?:\.(\d+))?)?(Z|[+-]\d{2}:\d{2})?)?",
                valuestring,
            )
            if match:
                groups = match.groups()
                self.hour = int(groups[0]) if groups[0] else None  # type: ignore
                self.minute = int(groups[1]) if groups[1] else None
                second_int = int(groups[2]) if groups[2] is not None else None
                fractional_second = groups[3]
                self.second = (
                    (
                        second_int
                        + (
                            float(f"0.{fractional_second}")
                            if fractional_second
                            else 0.0
                        )
                    )
                    if second_int is not None
                    else None
                )
                self.fraction_digits = _fraction_digits(
                    fractional_second if second_int is not None else None
                )
                self.hour_shift, self.minute_shift = _parse_timezone_offset(groups[4])
            else:
                raise FHIRPathRuntimeError(
                    f'Invalid string format "{valuestring}" for Time type'
                )
        elif value_time:
            self.hour = value_time.hour
            self.minute = value_time.minute
            self.second = value_time.second + value_time.microsecond / 1_000_000
            self.fraction_digits = 3 if value_time.microsecond else 0
            self.hour_shift = None
            self.minute_shift = None
            if value_time.tzinfo:
                offset = value_time.utcoffset()
                if offset is not None:
                    total_minutes = int(offset.total_seconds() // 60)
                    self.hour_shift = total_minutes // 60
                    self.minute_shift = total_minutes % 60
        if kwargs:
            for key, value in kwargs.items():
                setattr(self, key, value)

    def __str__(self) -> str:
        """`hh:mm:ss.fff`, to the precision of the value."""
        return _format_clock(
            self.hour,
            self.minute,
            self.second,
            self.fraction_digits,
            self.hour_shift,
            self.minute_shift,
        )

    def to_time(self):
        second_int = int(self.second) if self.second is not None else 0
        microsecond = round(((self.second or 0.0) % 1) * 1_000_000)
        return time(
            self.hour,
            self.minute or 0,
            second_int,
            microsecond,
            tzinfo=(
                timezone(
                    timedelta(
                        hours=self.hour_shift or 0, minutes=self.minute_shift or 0
                    )
                )
                if self.hour_shift is not None and self.minute_shift is not None
                else None
            ),
        )

    def _precision_parts(
        self, in_utc: bool = False
    ) -> tuple[Optional[int | float], ...]:
        if in_utc and self.hour_shift is not None and self.minute_shift is not None:
            # A fixed reference date absorbs a shift across midnight.
            _, _, _, hour, minute, second = _utc_clock_parts(
                2000, 1, 2, self.hour, self.minute, self.second,
                self.hour_shift, self.minute_shift,
            )
            return (hour, minute, second)
        return (self.hour, self.minute, self.second)

    def __comparison__(self, other, op) -> bool:
        """Apply `op` to the precision-wise comparison of two times.

        Times with a timezone are compared in UTC.

        Raises:
            TypePrecisionError: If the result depends on a component that only
                one of the times has, or only one of them has a timezone.
        """
        if isinstance(other, time):
            # A native time is compared with this one's missing components padded.
            return op(self.to_time(), other)
        if not isinstance(other, Time):
            raise TypeError(
                "Comparison can only be performed between Time objects or time instances"
            )
        self_zoned = self.hour_shift is not None
        other_zoned = other.hour_shift is not None
        if self_zoned != other_zoned:
            raise TypePrecisionError(
                "Comparison cannot be performed between Time values with different levels of precision (only one has a timezone)"
            )
        order = _compare_precisions(
            self._precision_parts(in_utc=self_zoned),
            other._precision_parts(in_utc=other_zoned),
            "Time",
        )
        return op(order, 0)

    def __lt__(self, other):
        return self.__comparison__(other, operator.lt)

    def __le__(self, other):
        return self.__comparison__(other, operator.le)

    def __gt__(self, other):
        return self.__comparison__(other, operator.gt)

    def __ge__(self, other):
        return self.__comparison__(other, operator.ge)

    def __eq__(self, other):
        return self.__comparison__(other, operator.eq)

    def __ne__(self, other):
        return self.__comparison__(other, operator.ne)

    def __add__(self, other):
        if not Quantity.is_quantity(other):
            return NotImplemented
        return _add_time_quantity(self, Quantity.parse_quantity(other), 1)

    def __sub__(self, other):
        if not Quantity.is_quantity(other):
            return NotImplemented
        return _add_time_quantity(self, Quantity.parse_quantity(other), -1)

    def to_python(self) -> "Time":
        return self


@dataclass
class DateTime(FHIRPathLiteral):
    year: int
    month: Optional[int]
    day: Optional[int]
    hour: Optional[int]
    minute: Optional[int]
    second: Optional[float]
    hour_shift: Optional[int]
    minute_shift: Optional[int]
    fraction_digits: int = 0  # fractional-second digits given (milliseconds at most)

    def __init__(
        self,
        valuestring: str | None = None,
        value_datetime: datetime | None = None,
        **kwargs,
    ):
        if valuestring:
            match = re.match(
                r"\@([0-9]{4})(?:-([0-9]{2})(?:-([0-9]{2}))?)?(?:T(?:(\d{2})(?:\:(\d{2})(?:\:(\d{2})(?:\.(\d+))?)?)?(Z|[+-]\d{2}:\d{2})?)?)?",
                valuestring,
            )
            if match:
                groups = match.groups()
                padded = list(groups) + [None] * (8 - len(groups))
                self.year = int(padded[0]) if padded[0] else None  # type: ignore
                self.month = int(padded[1]) if padded[1] else None
                self.day = int(padded[2]) if padded[2] else None
                self.hour = int(padded[3]) if padded[3] else None
                self.minute = int(padded[4]) if padded[4] else None
                second_int = int(padded[5]) if padded[5] is not None else None
                fractional_second = padded[6]
                self.second = (
                    (
                        second_int
                        + (
                            float(f"0.{fractional_second}")
                            if fractional_second
                            else 0.0
                        )
                    )
                    if second_int is not None
                    else None
                )
                self.fraction_digits = _fraction_digits(
                    fractional_second if second_int is not None else None
                )
                self.hour_shift, self.minute_shift = _parse_timezone_offset(padded[7])
            else:
                raise FHIRPathRuntimeError(
                    f'Invalid string format "{valuestring}" for DateTime type'
                )
        elif value_datetime:
            self.year = value_datetime.year
            self.month = value_datetime.month
            self.day = value_datetime.day
            self.hour = value_datetime.hour
            self.minute = value_datetime.minute
            self.second = value_datetime.second + value_datetime.microsecond / 1_000_000
            self.fraction_digits = 3 if value_datetime.microsecond else 0
            self.hour_shift = None
            self.minute_shift = None
            if value_datetime.tzinfo:
                offset = value_datetime.utcoffset()
                if offset is not None:
                    total_minutes = int(offset.total_seconds() // 60)
                    self.hour_shift = total_minutes // 60
                    self.minute_shift = total_minutes % 60
        else:
            if kwargs:
                for key, value in kwargs.items():
                    setattr(self, key, value)

    def __str__(self) -> str:
        """`yyyy-MM-ddThh:mm:ss.fff(+|-)hh:mm`, to the precision of the value."""
        text = _format_date(self.year, self.month, self.day)
        if self.hour is None:
            return text
        return f"{text}T" + _format_clock(
            self.hour,
            self.minute,
            self.second,
            self.fraction_digits,
            self.hour_shift,
            self.minute_shift,
        )

    def to_datetime(self):
        second_int = int(self.second) if self.second is not None else 0
        microsecond = round(((self.second or 0.0) % 1) * 1_000_000)
        return datetime(
            self.year,
            self.month or 1,
            self.day or 1,
            self.hour or 0,
            self.minute or 0,
            second_int,
            microsecond,
            tzinfo=(
                timezone(
                    timedelta(
                        hours=self.hour_shift or 0, minutes=self.minute_shift or 0
                    )
                )
                if self.hour_shift is not None and self.minute_shift is not None
                else None
            ),
        )

    def _has_timezone(self) -> bool:
        return self.hour is not None and self.hour_shift is not None

    def _precision_parts(
        self, in_utc: bool = False
    ) -> tuple[Optional[int | float], ...]:
        if in_utc and self._has_timezone():
            return _utc_clock_parts(
                self.year, self.month or 1, self.day or 1, self.hour,  # type: ignore[arg-type]
                self.minute, self.second,
                self.hour_shift, self.minute_shift or 0,  # type: ignore[arg-type]
            )
        return (self.year, self.month, self.day, self.hour, self.minute, self.second)

    def __comparison__(self, other, op) -> bool:
        """Apply `op` to the precision-wise comparison of two date/times.

        When both values have a time with a timezone, they are compared in
        UTC. A value without a time has no timezone and compares as given.

        Raises:
            TypePrecisionError: If the result depends on a component that only
                one of the values has, or both have a time and only one of them
                has a timezone.
        """
        if isinstance(other, datetime):
            # A native datetime is compared with this one's missing components padded.
            return op(self.to_datetime(), other)
        if not isinstance(other, DateTime):
            raise TypeError(
                "Comparison can only be performed between DateTime objects or datetime instances"
            )
        self_zoned, other_zoned = self._has_timezone(), other._has_timezone()
        if (
            self_zoned != other_zoned
            and self.hour is not None
            and other.hour is not None
        ):
            raise TypePrecisionError(
                "Comparison cannot be performed between DateTime values with different levels of precision (only one has a timezone)"
            )
        in_utc = self_zoned and other_zoned
        order = _compare_precisions(
            self._precision_parts(in_utc), other._precision_parts(in_utc), "DateTime"
        )
        return op(order, 0)

    def __lt__(self, other):
        return self.__comparison__(other, operator.lt)

    def __le__(self, other):
        return self.__comparison__(other, operator.le)

    def __gt__(self, other):
        return self.__comparison__(other, operator.gt)

    def __ge__(self, other):
        return self.__comparison__(other, operator.ge)

    def __eq__(self, other):
        return self.__comparison__(other, operator.eq)

    def __ne__(self, other):
        return self.__comparison__(other, operator.ne)

    def __add__(self, other):
        if not Quantity.is_quantity(other):
            return NotImplemented
        return _add_time_quantity(self, Quantity.parse_quantity(other), 1)

    def __sub__(self, other):
        if not Quantity.is_quantity(other):
            return NotImplemented
        return _add_time_quantity(self, Quantity.parse_quantity(other), -1)

    def to_python(self) -> "DateTime":
        return self
