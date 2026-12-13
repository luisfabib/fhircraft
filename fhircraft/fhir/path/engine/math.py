"""The tree navigation module contains the object representations of the math category FHIRPath operators/functions."""

from math import ceil, exp, floor, log, sqrt
from typing import Callable
from decimal import Decimal

from fhircraft.fhir.path.engine.core import (
    FHIRPathNode,
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathFunction,
    Literal,
)
from fhircraft.fhir.path.engine.literals import Date, DateTime, Quantity, Time
from fhircraft.exceptions import FHIRPathIncompatibleUnitsError, FHIRPathRuntimeError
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
]


class FHIRMathOperator(FHIRPathNode):
    """
    Abstract class definition for the category of math FHIRPath operators.
    """

    def __init__(
        self,
        left: FHIRPathNode | FHIRPathCollection,
        right: FHIRPathNode | FHIRPathCollection,
    ):
        self.left = left
        self.right = right

    def __str__(self):
        raise NotImplementedError("Subclasses must implement __str__ method.")

    def __repr__(self):
        return f"{self.__class__.__name__}({self.left!s}, {self.right!s})"

    def __eq__(self, other):
        return (
            isinstance(other, self.__class__)
            and other.left == self.left
            and other.right == self.right
        )

    def __hash__(self):
        return hash((self.left, self.right))


class Addition(FHIRMathOperator):
    """
    A representation of the FHIRPath [`+`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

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
        """
        from fhircraft.fhir.resources.base import IntegerBase, DecimalBase, StringBase

        left_value, right_value = _evaluate_and_prepare_collection_values(
            self, self.left, self.right, collection, environment
        )
        if left_value is None or right_value is None:
            return FHIRPathCollection()
        elif isinstance(left_value, (str, StringBase)) and isinstance(
            right_value, (str, StringBase)
        ):
            return FHIRPathCollection.wrap(left_value + right_value)
        elif isinstance(
            left_value, (int, float, IntegerBase, DecimalBase)
        ) and isinstance(right_value, (int, float, IntegerBase, DecimalBase)):
            if isinstance(left_value, (int, IntegerBase)) and isinstance(
                right_value, (int, IntegerBase)
            ):
                result = left_value + right_value
            else:
                result = float(Decimal(str(left_value)) + Decimal(str(right_value)))
            return FHIRPathCollection.wrap(result)
        # Quantity addition with unit compatibility check
        elif Quantity.is_quantity(left_value) and Quantity.is_quantity(right_value):
            try:
                return FHIRPathCollection.wrap(left_value + right_value)
            except FHIRPathIncompatibleUnitsError:
                return FHIRPathCollection()
        elif isinstance(left_value, (Date, DateTime, Time)) and Quantity.is_quantity(
            right_value
        ):
            return FHIRPathCollection.wrap(
                left_value + Quantity.parse_quantity(right_value)
            )
        else:
            raise FHIRPathRuntimeError(
                f"FHIRPath operator {self.__str__()} cannot add {type(left_value).__name__} and {type(right_value).__name__}."
            )

    def __str__(self):
        return f"{self.left} + {self.right}"


class Subtraction(FHIRMathOperator):
    """
    A representation of the FHIRPath [`-`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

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
        """
        from fhircraft.fhir.resources.base import IntegerBase, DecimalBase

        left_value, right_value = _evaluate_and_prepare_collection_values(
            self, self.left, self.right, collection, environment
        )
        if left_value is None or right_value is None:
            return FHIRPathCollection()
        elif isinstance(
            left_value, (int, float, IntegerBase, DecimalBase)
        ) and isinstance(right_value, (int, float, IntegerBase, DecimalBase)):
            if isinstance(left_value, (int, IntegerBase)) and isinstance(
                right_value, (int, IntegerBase)
            ):
                result = left_value - right_value
            else:
                result = float(Decimal(str(left_value)) - Decimal(str(right_value)))
            return FHIRPathCollection.wrap(result)
        # Quantity subtraction with unit compatibility check
        elif Quantity.is_quantity(left_value) and Quantity.is_quantity(right_value):
            try:
                return FHIRPathCollection.wrap(left_value - right_value)
            except FHIRPathIncompatibleUnitsError:
                return FHIRPathCollection()
        elif isinstance(left_value, (Date, DateTime, Time)) and Quantity.is_quantity(
            right_value
        ):
            return FHIRPathCollection.wrap(
                left_value - Quantity.parse_quantity(right_value)
            )
        else:
            raise FHIRPathRuntimeError(
                f"FHIRPath operator {self.__str__()} cannot subtract {type(left_value).__name__} and {type(right_value).__name__}."
            )

    def __str__(self):
        return f"{self.left} - {self.right}"


class Multiplication(FHIRMathOperator):
    """
    A representation of the FHIRPath [`*`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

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
        from fhircraft.fhir.resources.base import IntegerBase, DecimalBase

        left_value, right_value = _evaluate_and_prepare_collection_values(
            self, self.left, self.right, collection, environment
        )
        if left_value is None or right_value is None:
            return FHIRPathCollection()
        elif isinstance(
            left_value, (int, float, IntegerBase, DecimalBase)
        ) and isinstance(right_value, (int, float, IntegerBase, DecimalBase)):
            return FHIRPathCollection(
                [FHIRPathCollectionItem.wrap(left_value * right_value)]
            )
        elif Quantity.is_quantity(left_value) and Quantity.is_quantity(right_value):
            return FHIRPathCollection(
                [FHIRPathCollectionItem.wrap(left_value * right_value)]
            )
        else:
            raise FHIRPathRuntimeError(
                f"FHIRPath operator {self.__str__()} cannot multiply {type(left_value).__name__} and {type(right_value).__name__}."
            )

    def __str__(self):
        return f"{self.left} * {self.right}"


class Division(FHIRMathOperator):
    """
    A representation of the FHIRPath [`/`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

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
            left_value, (int, float, IntegerBase, DecimalBase)
        ) and isinstance(right_value, (int, float, IntegerBase, DecimalBase)):
            return FHIRPathCollection(
                [FHIRPathCollectionItem.wrap(left_value / right_value)]
            )
        elif Quantity.is_quantity(left_value) and Quantity.is_quantity(right_value):
            return FHIRPathCollection(
                [FHIRPathCollectionItem.wrap(left_value / right_value)]
            )
        else:
            raise FHIRPathRuntimeError(
                f"FHIRPath operator {self.__str__()} cannot divide {type(left_value).__name__} and {type(right_value).__name__}."
            )

    def __str__(self):
        return f"{self.left} / {self.right}"


class Div(FHIRMathOperator):
    """
    A representation of the FHIRPath [`div`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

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
            left_value, (int, float, IntegerBase, DecimalBase)
        ) and isinstance(right_value, (int, float, IntegerBase, DecimalBase)):
            if left_value < 0:
                return FHIRPathCollection.wrap(-(-left_value // right_value))
            else:
                return FHIRPathCollection.wrap(left_value // right_value)
        else:
            raise FHIRPathRuntimeError(
                f"FHIRPath operator {self.__str__()} cannot perform truncated division between {type(left_value).__name__} and {type(right_value).__name__}."
            )

    def __str__(self):
        return f"{self.left} div {self.right}"


class Mod(FHIRMathOperator):
    """
    A representation of the FHIRPath [`mod`](https://hl7.org/fhirpath/N1/#and) operator.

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
            left_value, (int, float, IntegerBase, DecimalBase)
        ) and isinstance(right_value, (int, float, IntegerBase, DecimalBase)):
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
        if isinstance(value, (int, float)):
            value = self.math_operation(value)
        elif isinstance(value, (IntegerBase, DecimalBase)) and value.value is not None:
            value = self.math_operation(value.value)
        elif Quantity.is_quantity(value):
            value = Quantity(self.math_operation(value.value), value.unit)
        else:
            raise FHIRPathRuntimeError(
                f"FHIRPath function {self.__class__.__name__}() cannot compute abs for {value} ({type(value).__name__})."
            )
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
                (float, int, IntegerBase, DecimalBase),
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
            (int, float),
        ) or (
            isinstance(exponent, IntegerBase) and (exponent := exponent.value) is None
        ):
            if exponent is None:
                return FHIRPathCollection()
            raise FHIRPathRuntimeError(
                "The exponent argument of the power function must be a number."
            )
        self.math_operation = lambda x: pow(x, exponent)
        return super().evaluate(collection, environment)


class Round(FHIRPathMathFunction):
    """
    A representation of the FHIRPath [`round`](https://hl7.org/fhirpath/N1/#roundprecision-integer-decimal) function.

    Attributes:
        precision (int): The number of decimal places to round to.
    """

    def __init__(self, precision: int | FHIRPathNode = 0):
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
            or precision < 0
        ):
            raise FHIRPathRuntimeError(
                "The precision argument of the round function must be a non-negative integer."
            )
        self.math_operation = lambda x: round(x, precision)
        return super().evaluate(collection, environment)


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
