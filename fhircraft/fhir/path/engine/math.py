"""The tree navigation module contains the object representations of the math category FHIRPath operators/functions."""

from math import ceil, exp, floor, isfinite, log, sqrt
from typing import Callable
from decimal import Decimal, InvalidOperation, localcontext

from fhircraft.fhir.path.engine.core import (
    FHIRPathOperator,
    FHIRPathNode,
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathFunction,
    Literal,
)
import fhircraft.fhir.path.engine.literals as System
from fhircraft.fhir.path.engine.literals import Date, DateTime, Quantity, Time
from fhircraft.fhir.path.engine.literals import Decimal as FHIRPathDecimal
from fhircraft.exceptions import (
    FHIRPathIncompatibleUnitsError,
    FHIRPathRuntimeError,
    FHIRPathTypeError,
)
from fhircraft.fhir.path.engine.environment import FHIRPathEnvironment
from fhircraft.fhir.path.utils import (
    _evaluate_and_prepare_collection_values,
)

__all__ = [
    "Addition",
    "Subtraction",
    "Multiplication",
    "Division",
    "Div",
    "Mod",
    "Abs",
    "Ceiling",
    "Exp",
    "Floor",
    "Ln",
    "Log",
    "Sqrt",
    "Truncate",
    "Power",
    "Round",
    "Polarity",
    "negate",
]


def negate(value):
    """The negation of a numeric or quantity *value*, keeping its FHIRPath type."""
    if isinstance(value, Quantity):
        return Quantity(-value.value, value.unit)
    if isinstance(value, (System.Long, System.Integer)):
        return type(value)(-int(value))
    if isinstance(value, FHIRPathDecimal):
        return FHIRPathDecimal(-value)
    return -value


def _to_decimal(value) -> FHIRPathDecimal:
    """Convert an int, float or decimal value into a FHIRPath Decimal."""
    return FHIRPathDecimal(value)


def _is_decimal_operation(left, right) -> bool:
    """Whether a binary operation must be carried out with Decimal arithmetic."""
    if isinstance(left, Quantity) or isinstance(right, Quantity):
        return False
    return isinstance(left, (float, Decimal)) or isinstance(right, (float, Decimal))


def _out_of_decimal_range(*values) -> bool:
    """
    Whether a decimal value, or the amount of a quantity, lies outside the range of
    FHIRPath Decimals (see `FHIRPathDecimal.in_range`). Operations on such values
    give an empty result.
    """
    for value in values:
        if isinstance(value, Quantity):
            value = value.value
        if isinstance(value, float) and not isfinite(value):
            return True
        if isinstance(value, Decimal) and not FHIRPathDecimal.in_range(value):
            return True
    return False


def _numeric_operands(left, right) -> tuple:
    """
    Unwrap FHIR primitive models and, when either operand is a decimal, convert
    both to FHIRPath Decimals (so that `decimal.Decimal` and `float` operands mix).
    Gives `(None, None)` when an operand is outside the FHIRPath Decimal range.
    """
    from fhircraft.fhir.resources.base import IntegerBase, DecimalBase

    if isinstance(left, (IntegerBase, DecimalBase)):
        left = left.value
    if isinstance(right, (IntegerBase, DecimalBase)):
        right = right.value
    if left is None or right is None:
        return left, right
    if _out_of_decimal_range(left, right):
        return None, None
    if _is_decimal_operation(left, right):
        return _to_decimal(left), _to_decimal(right)
    return left, right


def _check_additive_operands(operator: str, left, right) -> None:
    """
    Raise `FHIRPathTypeError` unless *left* and *right* can be added or subtracted:
    numbers and quantities with each other, strings with strings, and a date or
    time with a quantity on its right, such as `@1974-12-25 + 7 days`.
    """
    temporal = (Date, DateTime, Time)
    if isinstance(left, temporal):
        valid = isinstance(right, Quantity)
    elif isinstance(left, str):
        valid = isinstance(right, str)
    else:
        valid = not isinstance(right, (str, *temporal))
    if not valid:
        raise FHIRPathTypeError(
            f"Operator '{operator}' cannot be applied to "
            f"{type(left).__name__} and {type(right).__name__}"
        )


def _power(base, exponent):
    """*base* raised to *exponent*, or `None` when no real number represents the
    result, as for `(-1).power(0.5)`."""
    try:
        result = pow(base, exponent)
    except (InvalidOperation, ValueError, ZeroDivisionError, OverflowError):
        return None
    return None if isinstance(result, complex) else result


class FHIRPathMathOperator(FHIRPathOperator):
    """
    Abstract class definition for the category of math FHIRPath operators.
    """

    def _evaluate_left_and_right_as_numb(
        self,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> tuple[bool | None, bool | None]:
        left_boolean, right_boolean = super()._evaluate_left_and_right(
            collection, environment
        )
        if left_boolean is not None:
            left_boolean = self.validate_parameter(
                left_boolean, (System.Boolean,)
            ).to_python()
        if right_boolean is not None:
            right_boolean = self.validate_parameter(
                right_boolean, (System.Boolean,)
            ).to_python()
        return left_boolean, right_boolean


class Addition(FHIRPathMathOperator):
    """
    A representation of the FHIRPath [`+`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "+"

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Adds numeric and quantity operands, concatenates strings, and adds a
        time-valued quantity to Date, DateTime, or Time values.


        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If either expression evaluates to a non-singleton collection.
            FHIRPathTypeError: If the operands cannot be added, such as a date and an integer.
        """
        ALLOWED_TYPES = (
            System.Long,
            System.Integer,
            System.Decimal,
            System.Quantity,
            System.String,
            System.Date,
            System.DateTime,
            System.Time,
        )
        # Evaluate left and right operands
        left, right = self._evaluate_left_and_right(collection, environment)
        # If either value is None, return an empty collection.
        if left is None or right is None:
            return FHIRPathCollection()
        left = self.validate_parameter(left, ALLOWED_TYPES).to_python()
        right = self.validate_parameter(right, ALLOWED_TYPES).to_python()
        _check_additive_operands(self.operator, left, right)
        if _out_of_decimal_range(left, right):
            return FHIRPathCollection()
        # Perform addition based on the types of the operands
        if _is_decimal_operation(left, right):
            return FHIRPathCollection.wrap(
                _to_decimal(left) + _to_decimal(right)
            )
        else:
            try:
                result = left + right
            except FHIRPathIncompatibleUnitsError:
                # Quantities of incompatible units give nothing, but only a
                # time-valued quantity shifts a date or time.
                if isinstance(left, (Date, DateTime, Time)):
                    raise
                return FHIRPathCollection()
            if result is None:  # A date/time shifted beyond the range of dates
                return FHIRPathCollection()
            return FHIRPathCollection.wrap(result)


class Subtraction(FHIRPathMathOperator):
    """
    A representation of the FHIRPath [`-`](https://hl7.org/fhirpath/N1/#subtraction) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "-"

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Subtracts the right operand from the left operand for numeric and quantity
        operands, or subtracts a time-valued quantity from a Date, DateTime, or Time.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If either expression evaluates to a non-singleton collection.
            FHIRPathTypeError: If the operands cannot be subtracted, such as a date and an integer.
        """
        ALLOWED_TYPES = (
            System.Long,
            System.Integer,
            System.Decimal,
            System.Quantity,
            System.Date,
            System.DateTime,
            System.Time,
        )
        # Evaluate left and right operands
        left, right = self._evaluate_left_and_right(collection, environment)
        # If either value is None, return an empty collection.
        if left is None or right is None:
            return FHIRPathCollection()
        left = self.validate_parameter(left, ALLOWED_TYPES).to_python()
        right = self.validate_parameter(right, ALLOWED_TYPES).to_python()
        _check_additive_operands(self.operator, left, right)
        if _out_of_decimal_range(left, right):
            return FHIRPathCollection()
        # Perform subtraction based on the types of the operands
        if _is_decimal_operation(left, right):
            return FHIRPathCollection.wrap(
                _to_decimal(left) - _to_decimal(right)
            )
        else:
            try:
                result = left - right
            except FHIRPathIncompatibleUnitsError:
                # Quantities of incompatible units give nothing, but only a
                # time-valued quantity shifts a date or time.
                if isinstance(left, (Date, DateTime, Time)):
                    raise
                return FHIRPathCollection()
            if result is None:  # A date/time shifted beyond the range of dates
                return FHIRPathCollection()
            return FHIRPathCollection.wrap(result)


class Multiplication(FHIRPathMathOperator):
    """
    A representation of the FHIRPath [`*`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "*"

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Multiplies both arguments (supported for Integer, Decimal, and Quantity). For multiplication
        involving quantities, the resulting quantity will have the appropriate unit.


        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If either expression evaluates to a non-singleton collection.
        """
        ALLOWED_TYPES = (
            System.Long,
            System.Integer,
            System.Decimal,
            System.Quantity,
            System.Date,
            System.DateTime,
            System.Time,
        )
        # Evaluate left and right operands
        left, right = self._evaluate_left_and_right(collection, environment)
        # If either value is None, return an empty collection.
        if left is None or right is None:
            return FHIRPathCollection()
        left = self.validate_parameter(left, ALLOWED_TYPES).to_python()
        right = self.validate_parameter(right, ALLOWED_TYPES).to_python()
        if _out_of_decimal_range(left, right):
            return FHIRPathCollection()
        # Perform subtraction based on the types of the operands
        if _is_decimal_operation(left, right):
            return FHIRPathCollection.wrap(
                _to_decimal(left) * _to_decimal(right)
            )
        else:
            try:
                return FHIRPathCollection.wrap(left * right)
            except FHIRPathIncompatibleUnitsError:
                return FHIRPathCollection()


class Division(FHIRPathMathOperator):
    """
    A representation of the FHIRPath [`/`](https://hl7.org/fhirpath/N1/#division) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "/"

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Divides the left operand by the right operand (supported for Integer, Decimal, and Quantity).
        The result of a division is always Decimal, even if the inputs are both Integer. For integer division,
        use the `div` operator.
        If an attempt is made to divide by zero, the result is empty.
        For division involving quantities, the resulting quantity will have the appropriate unit.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If either expression evaluates to a non-singleton collection.
        """
        ALLOWED_TYPES = (
            System.Long,
            System.Integer,
            System.Decimal,
            System.Quantity,
            System.Date,
            System.DateTime,
            System.Time,
        )
        # Evaluate left and right operands
        left, right = self._evaluate_left_and_right(collection, environment)
        # If either value is None, return an empty collection.
        if left is None or right is None:
            return FHIRPathCollection()
        left = self.validate_parameter(left, ALLOWED_TYPES).to_python()
        right = self.validate_parameter(right, ALLOWED_TYPES).to_python()
        if _out_of_decimal_range(left, right):
            return FHIRPathCollection()
        if right == 0 or (isinstance(right, System.Quantity) and right.value == 0):
            return FHIRPathCollection()
        # Perform subtraction based on the types of the operands
        if _is_decimal_operation(left, right):
            return FHIRPathCollection.wrap(
                _to_decimal(left) / _to_decimal(right)
            )
        else:
            try:
                return FHIRPathCollection.wrap(left / right)
            except FHIRPathIncompatibleUnitsError:
                return FHIRPathCollection()


class Div(FHIRPathMathOperator):
    """
    A representation of the FHIRPath [`div`](https://hl7.org/fhirpath/N1/#div) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "div"

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Performs truncated division of the left operand by the right operand (supported for Integer and Decimal).

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If either expression evaluates to a non-singleton collection.
        """
        from fhircraft.fhir.resources.base import IntegerBase, DecimalBase

        left_value, right_value = _evaluate_and_prepare_collection_values(
            self, self.left, self.right, collection, environment
        )
        if left_value is None or right_value is None:
            return FHIRPathCollection()
        if (Quantity.is_quantity(right_value) and right_value.value == 0) or (
            right_value == 0
        ):
            return FHIRPathCollection()
        elif isinstance(
            left_value, (int, float, Decimal, IntegerBase, DecimalBase)
        ) and isinstance(right_value, (int, float, Decimal, IntegerBase, DecimalBase)):
            left_value, right_value = _numeric_operands(left_value, right_value)
            if left_value is None or right_value is None:
                return FHIRPathCollection()
            if left_value < 0:
                result = -(-left_value // right_value)
            else:
                result = left_value // right_value
            if isinstance(result, Decimal):
                result = int(result)
            return FHIRPathCollection.wrap(result)
        else:
            raise FHIRPathRuntimeError(
                f"FHIRPath operator {self.__str__()} cannot perform truncated division between {type(left_value).__name__} and {type(right_value).__name__}."
            )

    def __str__(self):
        return f"{self.left} div {self.right}"


class Mod(FHIRPathMathOperator):
    """
    A representation of the FHIRPath [`mod`](https://hl7.org/fhirpath/N1/#mod) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Computes the remainder of the truncated division of its arguments (supported for Integer and Decimal).

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If either expression evaluates to a non-singleton collection.
        """
        from fhircraft.fhir.resources.base import IntegerBase, DecimalBase

        left_value, right_value = _evaluate_and_prepare_collection_values(
            self, self.left, self.right, collection, environment
        )
        if left_value is None or right_value is None:
            return FHIRPathCollection()
        if (Quantity.is_quantity(right_value) and right_value.value == 0) or (
            right_value == 0
        ):
            return FHIRPathCollection()
        elif isinstance(
            left_value, (int, float, Decimal, IntegerBase, DecimalBase)
        ) and isinstance(right_value, (int, float, Decimal, IntegerBase, DecimalBase)):
            left_value, right_value = _numeric_operands(left_value, right_value)
            if left_value is None or right_value is None:
                return FHIRPathCollection()
            return FHIRPathCollection(
                [FHIRPathCollectionItem.wrap(left_value % right_value)]
            )
        else:
            raise FHIRPathRuntimeError(
                f"FHIRPath operator {self.__str__()} cannot perform modulo operation between {type(left_value).__name__} and {type(right_value).__name__}."
            )

    def __str__(self):
        return f"{self.left} mod {self.right}"


class FHIRPathMathFunction(FHIRPathFunction):
    """
    Abstract class definition for the category of math FHIRPath functions.
    """

    requires_value = True

    math_operation: Callable

    def _validate_collection(self, collection: FHIRPathCollection):
        if len(collection) == 0:
            return FHIRPathCollection()
        elif len(collection) > 1:
            raise FHIRPathRuntimeError("Input collection must be a singleton.")
        return collection

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Computes the computed value based on its argument (supported for Integer, Decimal and Quantity values).

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: For non-singleton collections.
        """
        from fhircraft.fhir.resources.base import IntegerBase, DecimalBase

        if not collection:
            return FHIRPathCollection()
        collection = self._validate_collection(collection)
        value = collection[0]
        if isinstance(value, (IntegerBase, DecimalBase)) and value.value is not None:
            value = value.value
        if _out_of_decimal_range(value):
            return FHIRPathCollection()
        if isinstance(value, (int, float, Decimal)):
            value = self.math_operation(value)
        elif Quantity.is_quantity(value):
            value = Quantity(self.math_operation(value.value), value.unit)
        else:
            raise FHIRPathRuntimeError(
                f"FHIRPath function {self.__class__.__name__}() cannot compute abs for {value} ({type(value).__name__})."
            )
        if value is None:  # A result that no number represents
            return FHIRPathCollection()
        if isinstance(value, (float, Decimal)) and not isinstance(value, FHIRPathDecimal):
            value = FHIRPathDecimal(value)
        return FHIRPathCollection([FHIRPathCollectionItem.wrap(value)])


class Abs(FHIRPathMathFunction):
    """
    A representation of the FHIRPath [`abs`](https://hl7.org/fhirpath/N1/#abs-integer-decimal-quantity) function.
    """

    math_operation = abs


class Ceiling(FHIRPathMathFunction):
    """
    A representation of the FHIRPath [`ceiling`](https://hl7.org/fhirpath/N1/#ceiling-integer) function.
    """

    math_operation = ceil


class Exp(FHIRPathMathFunction):
    """
    A representation of the FHIRPath [`exp`](https://hl7.org/fhirpath/N1/#exp-decimal) function.
    """

    math_operation = exp


class Floor(FHIRPathMathFunction):
    """
    A representation of the FHIRPath [`floor`](https://hl7.org/fhirpath/N1/#floor-integer) function.
    """

    math_operation = floor


class Ln(FHIRPathMathFunction):
    """
    A representation of the FHIRPath [`ln`](https://hl7.org/fhirpath/N1/#ln-decimal) function.
    """

    math_operation = log


class Log(FHIRPathMathFunction):
    """
    A representation of the FHIRPath [`log`](https://hl7.org/fhirpath/N1/#log-decimal) function.

    Attributes:
        base (int | Literal): The base of the logarithm. Must be an integer greater than 1.
    """

    def __init__(self, base: float | FHIRPathNode):
        self.base = Literal(base) if not isinstance(base, FHIRPathNode) else base

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Computes the logarithm of the input value to the specified base.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: For non-singleton collections or invalid base.
        """
        from fhircraft.fhir.resources.base import IntegerBase, DecimalBase

        if not collection:
            return FHIRPathCollection()
        collection = self._validate_collection(collection)
        if (
            not isinstance(
                base := self._evaluate_argument(
                    self.base, collection, environment
                ).single(),
                (float, int, Decimal, IntegerBase, DecimalBase),
            )
            or (
                isinstance(base, (IntegerBase, DecimalBase))
                and (base := base.value) is None
            )
            or base <= 1
        ):
            if base is None:
                return FHIRPathCollection()
            raise FHIRPathRuntimeError(
                f"The base argument of the log function must be a number greater than 1."
            )
        self.math_operation = lambda x: log(x, base)
        return super().evaluate(collection, environment)


class Power(FHIRPathMathFunction):
    """
    A representation of the FHIRPath [`power`](https://hl7.org/fhirpath/N1/#powerexponent-integer-decimal-integer-decimal) function.

    Attributes:
        exponent (int | float | Literal): The exponent to which the input value is raised.
    """

    def __init__(self, exponent: int | float | FHIRPathNode):
        self.exponent = (
            Literal(exponent) if not isinstance(exponent, FHIRPathNode) else exponent
        )

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Computes the input value raised to the specified exponent.
        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.
        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: For non-singleton collections or invalid exponent.
        """
        from fhircraft.fhir.resources.base import IntegerBase

        if not collection:
            return FHIRPathCollection()

        collection = self._validate_collection(collection)

        if not isinstance(
            exponent := self._evaluate_argument(
                self.exponent, collection, environment
            ).single(),
            (int, float, Decimal),
        ) or (
            isinstance(exponent, IntegerBase) and (exponent := exponent.value) is None
        ):
            if exponent is None:
                return FHIRPathCollection()
            raise FHIRPathRuntimeError(
                "The exponent argument of the power function must be a number."
            )
        self.math_operation = lambda x: _power(x, exponent)
        return super().evaluate(collection, environment)


class Round(FHIRPathMathFunction):
    """
    A representation of the FHIRPath [`round`](https://hl7.org/fhirpath/N1/#roundprecision-integer-decimal) function.

    Attributes:
        precision (int): The number of decimal places to round to.
    """

    def __init__(self, precision: int | FHIRPathNode | None = None):
        if precision is None:
            precision = 0
        self.precision = (
            Literal(precision) if not isinstance(precision, FHIRPathNode) else precision
        )

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Rounds the input value to the specified precision.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: For non-singleton collections or invalid precision.
        """
        from fhircraft.fhir.resources.base import IntegerBase

        if not collection:
            return FHIRPathCollection([])
        collection = self._validate_collection(collection)
        if (
            not isinstance(
                precision := self._evaluate_argument(
                    self.precision, collection, environment
                ).single(),
                int,
            )
            or (
                isinstance(precision, IntegerBase)
                and (precision := precision.value) is None
            )
        ):
            raise FHIRPathRuntimeError(
                "The precision argument of the round function must be an integer."
            )
        # A negative precision, or one beyond the precision of FHIRPath Decimals
        # (`1.5.round(2000000000)` would have two billion digits), gives empty.
        if not 0 <= precision <= FHIRPathDecimal.MAX_PRECISION:
            return FHIRPathCollection()
        self.math_operation = lambda x: _round(x, precision)
        return super().evaluate(collection, environment)


def _round(value, precision: int):
    """*value* rounded to *precision* decimal places, keeping all its integer digits."""
    if not isinstance(value, Decimal):
        return round(value, precision)
    with localcontext() as context:
        context.prec = max(context.prec, value.adjusted() + precision + 2)
        return round(value, precision)


class Sqrt(FHIRPathMathFunction):
    """
    A representation of the FHIRPath [`sqrt`](https://hl7.org/fhirpath/N1/#sqrt-decimal) function.
    """

    math_operation = sqrt

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        # Negative values should result in an empty collection for the truncate function.
        if len(collection) == 1:
            value = (
                collection[0].value
                if isinstance(collection[0], FHIRPathCollectionItem)
                else collection[0]
            )
            if isinstance(value, Quantity):
                value = value.value
            if value < 0:
                return FHIRPathCollection([])
        return super().evaluate(collection, environment)


class Truncate(FHIRPathMathFunction):
    """
    A representation of the FHIRPath [`truncate`](https://hl7.org/fhirpath/N1/#truncate-integer) function.
    """

    math_operation = int


class Polarity(FHIRPathNode):
    """
    A representation of the FHIRPath [polarity](https://build.fhir.org/ig/HL7/FHIRPath/en/#math) operators
    `+` and `-` applied to a single operand, e.g. `-Observation.value`.

    Attributes:
        operator (str): `+` or `-`.
        operand (FHIRPathNode): The operand.
    """

    def __init__(self, operator: str, operand: FHIRPathNode):
        if operator not in ("+", "-"):
            raise ValueError(f"Polarity operator must be '+' or '-', got {operator!r}")
        self.operator = operator
        self.operand = operand

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the operand (`+`) or its negation (`-`).

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection, empty if the operand is empty.

        Raises:
            FHIRPathRuntimeError: If the operand has more than one item.
            FHIRPathTypeError: If the operand is not an Integer, Long, Decimal or Quantity.
        """
        operand = self.operand.evaluate(collection, environment.copy()).with_values()
        if not operand:
            return FHIRPathCollection()
        if len(operand) > 1:
            raise FHIRPathRuntimeError(
                f"Operand of the polarity operator {self.operator} must be an empty or singleton collection."
            )
        value = self.validate_parameter(
            operand[0], (System.Long, System.Integer, System.Decimal, System.Quantity)
        )
        return FHIRPathCollection.wrap(negate(value) if self.operator == "-" else value)

    def __str__(self):
        if isinstance(self.operand, FHIRPathOperator):
            return f"{self.operator}({self.operand})"
        return f"{self.operator}{self.operand}"

    def __repr__(self):
        return f"{type(self).__name__}({self.operator!r}, {self.operand!r})"

    def __eq__(self, other):
        return (
            isinstance(other, Polarity)
            and other.operator == self.operator
            and other.operand == self.operand
        )

    def __hash__(self):
        return hash((self.operator, self.operand))
