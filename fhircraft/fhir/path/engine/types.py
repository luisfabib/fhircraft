"""The tree navigation module contains the object representations of the types category FHIRPath operators/functions."""

__all__ = [
    "Is",
    "LegacyIs",
    "As",
    "LegacyAs",
    "Type",
]

from collections.abc import Mapping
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
    fhir_release,
)
from fhircraft.exceptions import FHIRPathRuntimeError
from fhircraft.fhir.path.accessors import mapping_model_for
from fhircraft.fhir.path.engine.environment import FHIRPathEnvironment
from fhircraft.fhir.path.type_structures import ClassInfo, SimpleTypeInfo, TypeInfo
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


def _fhir_model_of(
    item: FHIRPathCollectionItem, environment: FHIRPathEnvironment
) -> type | None:
    """
    The FHIR model class of an item's value, or `None` if the value is not known to be a FHIR value.

    Models give their own class. Raw JSON values (a `True` read from `Patient.active`) give the
    model their location declares, and resource mappings the model of their `resourceType`.
    Literals and other values without a known location are System values.
    """
    from fhircraft.fhir.resources.base import FHIRBaseModel

    value = item.value
    if isinstance(value, FHIRBaseModel):
        return type(value)
    accessor = item.accessor
    if isinstance(value, Mapping):
        model = accessor.mapping_model(value) if accessor is not None else None
        if model is None and "resourceType" in value:
            model = mapping_model_for(value, fhir_release(environment))
        return model
    if accessor is None:
        return None
    models = accessor.value_types()
    if len(models) == 1:
        return models[0]
    # The base name of a type-choice element of a mapping declares the type of the key present.
    return accessor._declared_model() if models else None


def _fhir_base_type(model: type) -> str:
    """Qualified name of the FHIR type a FHIR model class derives from, `System.Any` for root types."""
    own_type = getattr(model, "_type", None)
    for base in model.__mro__[1:]:
        base_type = base.__dict__.get("_type")
        if isinstance(base_type, str) and base_type != own_type:
            return f"FHIR.{base_type}"
    return "System.Any"


def _system_type_name(value: Any) -> str | None:
    """The name of the System type of a value, or `None` if it is not a System value."""
    if isinstance(value, bool):
        return "Boolean"
    if isinstance(value, fhirpath_literals.Long):
        return "Long"
    if isinstance(value, int):
        return "Integer"
    if isinstance(value, str):
        return "String"
    if isinstance(value, (float, PythonDecimal)):
        return "Decimal"
    for literal in (
        fhirpath_literals.Quantity,
        fhirpath_literals.DateTime,
        fhirpath_literals.Date,
        fhirpath_literals.Time,
    ):
        if isinstance(value, literal):
            return literal.__name__
    return None


def type_info(
    item: FHIRPathCollectionItem, environment: FHIRPathEnvironment
) -> TypeInfo | None:
    """
    The FHIRPath type information about the value of a collection item.

    Args:
        item (FHIRPathCollectionItem): The item.
        environment (FHIRPathEnvironment): The environment context for the evaluation.

    Returns:
        TypeInfo | None: A `SimpleTypeInfo` for primitive values, a `ClassInfo` for values of complex
            types and resources, or `None` if the type of the value is unknown.
    """
    from fhircraft.fhir.resources.base.primitives import FHIRPrimitiveModel

    model = _fhir_model_of(item, environment)
    if model is not None and isinstance(getattr(model, "_type", None), str):
        info = SimpleTypeInfo if issubclass(model, FHIRPrimitiveModel) else ClassInfo
        return info(namespace="FHIR", name=model._type, baseType=_fhir_base_type(model))
    name = _system_type_name(item.value)
    if name is None:
        return None
    return SimpleTypeInfo(namespace="System", name=name, baseType="System.Any")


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

    def _get_singleton_item(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollectionItem | None:
        left_collection = _evaluate_fhirpath_collection(
            self.left, collection, environment
        )
        if len(left_collection) == 0:
            return None
        if len(left_collection) > 1:
            raise FHIRPathRuntimeError(
                f"FHIRPath operator {self.__str__()} expected a singleton collection for the left expression, instead got a {len(collection)}-items collection."
            )
        return left_collection._items[0]

    def _validate_type_specifier(
        self, item: FHIRPathCollectionItem, environment: FHIRPathEnvironment
    ) -> bool:
        """
        Whether the item's value is of the type the type specifier names, or a subtype of it.

        Raises:
            FHIRPathEvaluationError: If the type specifier cannot be resolved (see
                `TypeSpecifier.resolve`).
        """
        # Lazy import to avoid circular dependencies
        from fhircraft.fhir.resources.datatypes import utils as type_utils

        namespace, type_ = self.type_specifier.resolve(environment)
        value = item.value
        model = _fhir_model_of(item, environment)
        if namespace == "FHIR":
            if model is not None:
                return issubclass(model, type_)
            # Handle the FHIRPath literal types as special cases
            if isinstance(value, fhirpath_literals.Quantity):
                return type_.__name__ == "Quantity"
            elif isinstance(value, fhirpath_literals.Date):
                return type_.__name__ == "Date"
            elif isinstance(value, fhirpath_literals.DateTime):
                return type_.__name__ == "DateTime"
            elif isinstance(value, fhirpath_literals.Time):
                return type_.__name__ == "Time"
            return (
                (
                    _holds_primitive_value_type(value, type_)
                    and type_utils.is_fhir_primitive_type(value, type_)
                )
                or type_utils.is_fhir_complex_type(value, type_)
                or type_utils.is_fhir_resource_type(value, type_)
            )
        # System namespace: FHIR values are not System values
        if type_ is None or model is not None:
            return False
        if type_ is fhirpath_literals.Decimal and isinstance(
            value, (float, PythonDecimal)
        ):
            # Plain floats and decimals are System.Decimal values
            return True
        if type_ is int and isinstance(value, bool):
            return False
        return isinstance(value, type_)

    def _declared_types(self, environment: FHIRPathEnvironment) -> tuple[type, ...]:
        """The FHIR model classes the type specifier declares a cast's items to have.

        Empty for System types, which have no elements.
        """
        namespace, type_ = self.type_specifier.resolve(environment)
        if namespace != "FHIR" or getattr(type_, "model_fields", None) is None:
            return ()
        return (type_,)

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
        item = self._get_singleton_item(collection, environment)
        if item is None:
            return FHIRPathCollection()
        return FHIRPathCollection(
            [FHIRPathCollectionItem.wrap(self._validate_type_specifier(item, environment))]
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
        item = self._get_singleton_item(collection, environment)
        if item is None:
            return FHIRPathCollection()
        # Even when the cast leaves nothing, its result has the type it names.
        return FHIRPathCollection(
            [item] if self._validate_type_specifier(item, environment) else [],
            declared_types=self._declared_types(environment),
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


class Type(FHIRPathFunction):
    """
    A representation of the FHIRPath [`type()`](https://hl7.org/fhirpath/#type--collection) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the type information for each item of the input collection: a `SimpleTypeInfo` for
        primitive values (`System.Integer`, `FHIR.boolean`) and a `ClassInfo` for values of complex
        types and resources (`FHIR.Patient`). Items whose type is unknown are left out, so an empty
        input collection gives an empty result.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The type information of the input items.
        """
        return FHIRPathCollection(
            info
            for item in collection._items
            if (info := type_info(item, environment)) is not None
        )

    def __str__(self):
        return "type()"

    def __repr__(self):
        return "Type()"

    def __eq__(self, other):
        return isinstance(other, Type)

    def __hash__(self):
        return hash("type()")
