"""The tree navigation module contains the object representations of the types category FHIRPath operators/functions."""

__all__ = [
    "Is",
    "LegacyIs",
    "As",
    "LegacyAs",
]

from decimal import Decimal as PythonDecimal
from typing import Any, get_args

import fhircraft.fhir.path.engine.literals as fhirpath_literals
from fhircraft.fhir.path.engine.core import (
    FHIRPathNode,
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathFunction,
    TypeSpecifier,
    This,
)
from fhircraft.exceptions import FHIRPathRuntimeError
from fhircraft.fhir.path.engine.environment import FHIRPathEnvironment
from fhircraft.fhir.path.utils import _evaluate_fhirpath_collection


def _holds_primitive_value_type(value: Any, type_: type) -> bool:
    """
    Whether a plain value has the Python type a FHIR primitive model stores, without coercion.

    Validating the value against the model would coerce it (`'1'` and `true` to an integer,
    `1` to a decimal), so the value's own type is checked first. A boolean is not an integer
    and an integer is not a decimal.
    """
    from fhircraft.fhir.resources.base.primitives import FHIRPrimitiveModel

    if not (isinstance(type_, type) and issubclass(type_, FHIRPrimitiveModel)):
        return False
    field = type_.model_fields.get("value")
    if field is None:
        return False
    value_types = tuple(
        arg
        for arg in (get_args(field.annotation) or (field.annotation,))
        if isinstance(arg, type) and arg is not type(None)
    )
    if PythonDecimal in value_types:
        value_types += (float,)
    if isinstance(value, bool) and bool not in value_types:
        return False
    return isinstance(value, value_types)


class FHIRTypesOperator(FHIRPathNode):
    """
    Abstract class definition for the category of types FHIRPath operators.
    """

    def __init__(
        self,
        left: FHIRPathNode | FHIRPathCollection,
        type_specifier: TypeSpecifier,
    ):
        self.type_specifier = type_specifier
        self.left = left

    def _get_singleton_collection_value(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> Any:
        left_collection = _evaluate_fhirpath_collection(
            self.left, collection, environment
        )
        if len(left_collection) == 0:
            return None
        if len(left_collection) > 1:
            raise FHIRPathRuntimeError(
                f"FHIRPath operator {self.__str__()} expected a singleton collection for the left expression, instead got a {len(collection)}-items collection."
            )
        return left_collection[0]

    def _validate_type_specifier(
        self, value: Any, environment: FHIRPathEnvironment
    ) -> bool:
        """
        Validates the type specifier against the known FHIR types.
        Raises an error if the type specifier is not valid.
        """
        # Laxy import to avoid circular dependencies
        from fhircraft.fhir.resources.datatypes import utils as type_utils
        from fhircraft.fhir.resources.base import FHIRBaseModel

        type_: type = self.type_specifier.evaluate(FHIRPathCollection(), environment)[0]
        namespace = self.type_specifier.namespace or "FHIR"
        if namespace == "FHIR":
            # Handle the FHIRPath literal types as special cases
            if isinstance(value, FHIRBaseModel):
                return isinstance(value, type_)
            elif isinstance(value, fhirpath_literals.Quantity):
                return type_.__name__ == "Quantity"
            elif isinstance(value, fhirpath_literals.Date):
                return type_.__name__ == "Date"
            elif isinstance(value, fhirpath_literals.DateTime):
                return type_.__name__ == "DateTime"
            elif isinstance(value, fhirpath_literals.Time):
                return type_.__name__ == "Time"
            else:
                return (
                    (
                        _holds_primitive_value_type(value, type_)
                        and type_utils.is_fhir_primitive_type(value, type_)
                    )
                    or type_utils.is_fhir_complex_type(value, type_)
                    or type_utils.is_fhir_resource_type(value, type_)
                )
        elif namespace == "System":
            if type_ is fhirpath_literals.Decimal and isinstance(
                value, (float, PythonDecimal)
            ):
                # Plain floats and decimals (e.g. FHIR decimal primitive values) are System.Decimal values
                return True
            return isinstance(value, type_)
        else:
            raise FHIRPathRuntimeError(
                f"Invalid type specifier namespace '{self.type_specifier.namespace}' in operator {self.__str__()}. Expected 'FHIR' or 'System'."
            )

    def __str__(self):
        raise NotImplementedError("Subclasses must implement __str__ method.")

    def __repr__(self):
        return f"{self.__class__.__name__}({self.left!s}, {self.type_specifier!s})"

    def __eq__(self, other):
        return (
            isinstance(other, self.__class__)
            and other.left == self.left
            and other.type_specifier == self.type_specifier
        )

    def __hash__(self):
        return hash((self.left, self.type_specifier))


class Is(FHIRTypesOperator):
    """
    A representation of the FHIRPath [`is`](https://hl7.org/fhirpath/N1/#is) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        type_specifier (str): Type specifier.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        If the left operand is a collection with a single item and the second operand is a type identifier,
        this operator returns true if the type of the left operand is the type specified in the second operand,
        or a subclass thereof. If the input value is not of the type, this operator returns false. If the identifier
        cannot be resolved to a valid type identifier, the evaluator will throw an error. If the input collections
        contains more than one item, the evaluator will throw an error. In all other cases this operator returns the empty collection.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If either expression evaluates to a non-singleton collection.
        """
        value = self._get_singleton_collection_value(collection, environment)
        if value is None:
            return FHIRPathCollection()
        return FHIRPathCollection(
            [
                FHIRPathCollectionItem.wrap(
                    self._validate_type_specifier(value, environment)
                )
            ]
        )

    def __str__(self):
        return f"{self.left} is {self.type_specifier}"


class LegacyIs(FHIRPathFunction):
    """
    The is() function is supported for backwards compatibility with previous implementations of FHIRPath.
    Just as with the is keyword, the type argument is an identifier that must resolve to the name of a type
    in a model.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        type_specifier (str): Type specifier.
    """

    def __init__(self, type_specifier: TypeSpecifier):
        self.type_specifier = type_specifier

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Evaluates the legacy is() function, which is equivalent to using the is keyword with a type specifier.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If either expression evaluates to a non-singleton collection.
        """
        return Is(This(), self.type_specifier).evaluate(collection, environment)

    def __str__(self):
        return f"is({self.type_specifier})"


class As(FHIRTypesOperator):
    """
    A representation of the FHIRPath [`as`](https://hl7.org/fhirpath/N1/#as) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        type_specifier (str): Type specifier.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        If the left operand is a collection with a single item and the second operand is an identifier,
        this operator returns the value of the left operand if it is of the type specified in the second
        operand, or a subclass thereof. If the identifier cannot be resolved to a valid type identifier,
        the evaluator will throw an error. If there is more than one item in the input collection, the
        evaluator will throw an error. Otherwise, this operator returns the empty collection.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If either expression evaluates to a non-singleton collection.
        """
        value = self._get_singleton_collection_value(collection, environment)
        if value is None:
            return FHIRPathCollection()
        return (
            FHIRPathCollection([FHIRPathCollectionItem.wrap(value)])
            if self._validate_type_specifier(value, environment)
            else FHIRPathCollection()
        )

    def __str__(self):
        return f"{self.left} as {self.type_specifier}"


class LegacyAs(FHIRPathFunction):
    """
    The as() function is supported for backwards compatibility with previous implementations of FHIRPath.
    Just as with the as keyword, the type argument is an identifier that must resolve to the name of a type
    in a model.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        type_specifier (str): Type specifier.
    """

    def __init__(self, type_specifier: TypeSpecifier):
        self.type_specifier: TypeSpecifier = type_specifier

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Evaluates the legacy as() function, which is equivalent to using the as keyword with a type specifier.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If either expression evaluates to a non-singleton collection.
        """
        return As(This(), self.type_specifier).evaluate(collection, environment)

    def __str__(self):
        return f"as({self.type_specifier})"
