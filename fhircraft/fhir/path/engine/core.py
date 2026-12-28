import datetime
import functools
import inspect
import logging
import warnings
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Any, List, TypeVar

from fhircraft.exceptions import (
    FHIRPathEvaluationError,
    FHIRPathException,
    FHIRPathWarning,
)
from fhircraft.exceptions import FHIRPathRuntimeError
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.utils import ensure_list
from fhircraft.fhir.path.accessors import (
    RootAccessor,
    _type_name,
    mapping_model_for,
    models_lack,
    typed_choice_names_allowed,
    unknown_elements_allowed,
)
from fhircraft.fhir.path.collection import (
    FHIRPathCollection,
    FHIRPathCollectionItem,
)
from fhircraft.fhir.path.engine import literals as System

if TYPE_CHECKING:
    from fhircraft.fhir.resources.base import FHIRPrimitiveModel
    from fhircraft.fhir.path.engine.literals import FHIRPathLiteral

# Get logger name
logger = logging.getLogger(__name__)

TLiteralType = TypeVar("TLiteralType", bound="FHIRPathLiteral")

__all__ = [
    "FHIRPathNode",
    "FHIRPathCollection",
    "FHIRPathCollectionItem",
    "FHIRPathFunction",
    "Element",
    "This",
    "Literal",
    "EmptyCollection",
    "Invocation",
    "RootElement",
    "TypeSpecifier",
]


def _targets_of(collection: FHIRPathCollection) -> tuple:
    """Writable targets of any collection-like (plain lists derive them from their items)."""
    targets = collection.targets
    if targets is not None:
        return targets
    return tuple(
        item.accessor for item in collection._items if item.accessor is not None
    )


class FHIRPathNode(ABC):
    """Abstract base class for one node of a parsed FHIRPath expression tree.

    A node represents a single grammar production -- an element access, an
    invocation, a literal, a function call -- and `evaluate()` transforms an
    input collection into an output collection.
    """

    def validate_parameter(
        self,
        value: Any,
        allowed_types: tuple[type["FHIRPathLiteral"], ...],
    ) -> "FHIRPathLiteral":
        """Validate and implicitly convert a function or operator parameter."""
        from fhircraft.fhir.path.conversion import validate_fhirpath_parameter

        return validate_fhirpath_parameter(value, allowed_types)

    def trace(
        self,
        data: Any,
        verbose: bool = False,
        environment: FHIRPathEnvironment | None = None,
    ) -> List[str]:
        """
        Returns a trace of evaluation steps for debugging purposes.

        Args:
            data: The data to evaluate the FHIRPath expression against.
            verbose: If True, includes detailed information about each step.

        Returns:
            List[str]: A list of trace messages showing the evaluation steps.
        """
        trace_messages = []

        def trace_step(message: str, level: int = 0):
            indent = "  " * level
            trace_messages.append(f"{indent}{message}")

        try:
            # Start tracing
            trace_step(f"Starting evaluation of: {self}")
            trace_step(f"Input data type: {type(data).__name__}")

            if verbose:
                trace_step(f"Input data: {repr(data)[:100]}...")

            # Wrap data and trace collection creation
            wrapped_data = FHIRPathCollection(
                FHIRPathCollectionItem.wrap(item) for item in ensure_list(data)
            )
            trace_step(f"Created collection with {len(wrapped_data)} items")

            if verbose:
                for i, item in enumerate(wrapped_data._items):
                    trace_step(
                        f"  Item {i}: {type(item.value).__name__} = {repr(item.value)[:50]}...",
                        1,
                    )

            # Evaluate and trace results
            result_collection = self._evaluate_wrapped(wrapped_data, environment)
            trace_step(f"Evaluation completed: {len(result_collection)} results")

            if verbose:
                for i, item in enumerate(result_collection._items):
                    trace_step(
                        f"  Result {i}: {type(item.value).__name__} = {repr(item.value)[:50]}...",
                        1,
                    )
                    if item.canonical_path:
                        trace_step(f"    Canonical Path: {item.canonical_path}", 2)
                    if item.accessor is not None and item.accessor.parent is not None:
                        trace_step(
                            f"    Parent Canonical Path: {item.accessor.parent.canonical_path}",
                            2,
                        )

            # Extract values for final result
            trace_step(f"Final result: {len(result_collection)} values")

        except Exception as e:
            trace_step(f"ERROR during evaluation: {type(e).__name__}: {str(e)}")
            trace_step(f"Expression: {self}")

        return trace_messages

    def debug_info(self, data: Any) -> dict:
        """
        Returns debugging information about the evaluation.

        Args:
            data: The data to evaluate the FHIRPath expression against.

        Returns:
            (dict): A dictionary containing debugging information including:
                - expression: String representation of the FHIRPath expression
                - expression_type: Type of the FHIRPath expression
                - input_data_type: Type of the input data
                - input_data_size: Size/length of input data if applicable
                - result_count: Number of results from evaluation
                - result_types: Types of result values
                - evaluation_success: Whether evaluation completed successfully
                - error: Error information if evaluation failed
                - collection_items: Information about FHIRPathCollectionItem objects
        """
        debug_data = {
            "expression": str(self),
            "expression_type": type(self).__name__,
            "expression_repr": repr(self),
            "input_data_type": type(data).__name__,
            "input_data_size": None,
            "result_count": 0,
            "result_types": [],
            "result_values": [],
            "evaluation_success": False,
            "error": None,
            "collection_items": [],
            "trace": [],
        }

        try:
            # Analyze input data
            if hasattr(data, "__len__") and not isinstance(data, str):
                debug_data["input_data_size"] = len(data)

            # Get trace information
            debug_data["trace"] = self.trace(data, verbose=True)

            # Perform evaluation
            result_collection = self._evaluate_wrapped(data)

            # Analyze results
            debug_data["result_count"] = len(result_collection)
            debug_data["evaluation_success"] = True

            for item in result_collection._items:
                debug_data["result_types"].append(type(item.value).__name__)
                debug_data["result_values"].append(repr(item.value)[:100])

                # Collection item details
                item_info = {
                    "value_type": type(item.value).__name__,
                    "value_repr": repr(item.value)[:100],
                    "canonical_path": (
                        str(item.canonical_path) if item.canonical_path else None
                    ),
                    "has_parent": item.accessor is not None
                    and item.accessor.parent is not None,
                    "is_writable": item.accessor is not None,
                    "element": item.accessor.element if item.accessor else None,
                    "index": item.accessor.index if item.accessor else None,
                }
                debug_data["collection_items"].append(item_info)

            # Remove duplicates from result_types
            debug_data["result_types"] = list(set(debug_data["result_types"]))

        except Exception as e:
            debug_data["evaluation_success"] = False
            debug_data["error"] = {
                "type": type(e).__name__,
                "message": str(e),
                "expression": str(self),
            }

            # Still try to get trace even if evaluation failed
            try:
                debug_data["trace"] = self.trace(data, verbose=True)
            except Exception:
                debug_data["trace"] = [
                    f"Failed to generate trace for expression: {self}"
                ]

        return debug_data

    @abstractmethod
    def evaluate(
        self,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> FHIRPathCollection:
        """
        Evaluates the current object against the provided FHIRPathCollection.

        Args:
            collection (FHIRPathCollection): The collection of FHIRPath elements to evaluate.
            environment (dict): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The result of the evaluation as a FHIRPathCollection.

        Raises:
            NotImplementedError: This method must be implemented by subclasses.
        """
        raise NotImplementedError()

    def single(
        self,
        data: Any,
        default: Any = None,
        environment: FHIRPathEnvironment | None = None,
    ) -> Any:
        """
        Evaluates the FHIRPath expression and returns a single value.

        Args:
            data: The data to evaluate the FHIRPath expression against.
            default: The default value to return if no matches are found.
            environment: Optional FHIRPath environment for the evaluation.

        Returns:
            Any: The single matching value.

        Raises:
            FHIRPathRuntimeError: If more than one value is found.
        """
        collection = self._evaluate_wrapped(data, environment)
        values = collection
        if len(values) == 0:
            return default
        elif len(values) == 1:
            return values[0]
        else:
            raise FHIRPathRuntimeError(
                f"Expected single value but found {len(values)} values. "
                f"Use values() to retrieve multiple values or first() to get the first one."
            )

    def count(self, data: Any, environment: FHIRPathEnvironment | None = None) -> int:
        """
        Returns the number of values that match the FHIRPath expression.

        Args:
            data: The data to evaluate the FHIRPath expression against.
            environment: Optional FHIRPath environment for the evaluation.

        Returns:
            int: The number of matching values.
        """
        return len(self._evaluate_wrapped(data, environment))

    def __init_subclass__(cls, **kwargs):
        """
        Called when a class is subclassed. Ensures that any non-abstract subclass of `FHIRPath`
        overrides the `evaluate` method. Raises a TypeError if the subclass does not provide its own
        implementation of `evaluate`.

        Args:
            **kwargs (Dict): Arbitrary keyword arguments passed to the superclass.

        Raises:
            TypeError: If a non-abstract subclass does not override the `evaluate` method.
        """
        if not inspect.isabstract(cls) and cls.evaluate == FHIRPathNode.evaluate:
            raise TypeError(
                "Subclasses of `FHIRPath` must override the `evaluate` method"
            )
        super().__init_subclass__(**kwargs)

    def _evaluate_wrapped(
        self, data: Any, environment: FHIRPathEnvironment | None = None
    ) -> FHIRPathCollection:

        collection = FHIRPathCollection.wrap(data)
        context = collection[0] if len(collection) == 1 else list(collection)
        base_environment = (
            environment if environment is not None else FHIRPathEnvironment.empty()
        )
        return self.evaluate(
            collection, base_environment.with_fhir_environment(context)
        )

    def values(
        self, data: Any, environment: FHIRPathEnvironment | None = None
    ) -> list[Any]:
        """Evaluate the expression against raw *data* and return the matching values.

        Intended for data that is not a Fhircraft model (dictionaries, JSON).
        """
        return list(self._evaluate_wrapped(data, environment))

    def _invoke(self, invocation: "FHIRPathNode") -> "FHIRPathNode":
        """
        Invoke the FHIRPath expression on the given collection.

        Args:
            invocation (FHIRPathNode): The FHIRPath expression to invoke.

        Returns:
            Invocation[Self, FHIRPathNode]: The resulting invocation after processing.
        """
        return Invocation(self, invocation)

    def __repr__(self) -> str:
        return f"{type(self).__name__}()"


class FHIRPathFunction(FHIRPathNode, ABC):
    """
    Abstract base class representing a FHIRPath function, used for functional evaluation of collections.

    Arguments of regular functions are evaluated against the input of the evaluation (`%context`),
    not against the collection the function is invoked on. Only the scoped functions (`where`,
    `select`, `repeat`, `all`, `exists`, `iif`, `trace`, `aggregate`, ...) define `$this`/`$index`
    for their arguments by iterating over their input, and evaluate them directly with
    `environment.with_context(...)`.

    Functions that need the value of their input set `requires_value`: FHIR
    primitives without a value (only an `id` or extensions) are then left out of
    their input, so that such a primitive is taken as empty.
    """

    #: Whether the function evaluates FHIR primitives without a value as empty input.
    requires_value: bool = False

    def __init_subclass__(cls, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)
        evaluate = cls.__dict__.get("evaluate")
        if (
            not cls.requires_value
            or evaluate is None
            or getattr(evaluate, "_takes_values", False)
        ):
            return

        @functools.wraps(evaluate)
        def evaluate_values(
            self: "FHIRPathFunction",
            collection: FHIRPathCollection,
            environment: FHIRPathEnvironment,
        ) -> FHIRPathCollection:
            return evaluate(self, collection.with_values(), environment)

        evaluate_values._takes_values = True  # type: ignore[attr-defined]
        cls.evaluate = evaluate_values  # type: ignore[method-assign]

    def _validate_as_singleton(self, collection: FHIRPathCollection) -> str:
        """
        Validates the input collection of a FHIRPath string manipulation function.

        Args:
            collection (FHIRPathCollection): Collection to be validated.

        Returns:
            str: The validated string from the collection.

        Raises:
            FHIRPathException: If input collection has more than one item.
            FHIRPathException: If the item in the input collection is not a string.
        """
        if len(collection) > 1:
            raise FHIRPathException(
                f"FHIRPath function {self.__str__()} expected a single-item collection, instead got a {len(collection)}-items collection."
            )
        return collection._items[0].typed_value

    @staticmethod
    def _evaluate_argument(
        argument: "FHIRPathNode | FHIRPathCollection",
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> FHIRPathCollection:
        """Evaluate the argument of a regular (non-scoped) function against `%context`.

        Falls back to the input `collection` if the environment carries no `%context`.
        """
        if isinstance(argument, FHIRPathCollection):
            return argument
        if not isinstance(argument, FHIRPathNode):
            return FHIRPathCollection.wrap(argument)
        # Important, we create a local copy of the environment to avoid mutating the original one during evaluation.
        local_environment = environment.copy()
        # If argument is within a scope context and $this is defined, use it as the context for evaluation.
        # otherwise, fall back to the context collection from the environment
        context = (
            local_environment.scoped_context_collection()
            or local_environment.context_collection(collection)
        )
        return argument.evaluate(context, local_environment)

    def __arguments__(self):
        return [
            getattr(self, key)
            for key in inspect.signature(self.__init__).parameters
            if key != "self" and hasattr(self, key)
        ]

    def __eq__(self, other):
        return (
            isinstance(other, self.__class__)
            and self.__arguments__() == other.__arguments__()
        )

    def __str__(self):
        return f"{self.__class__.__name__[0].lower() + self.__class__.__name__[1:]}({', '.join([str(arg) for arg in self.__arguments__() if arg is not None])})"

    def __repr__(self):
        return f"{self.__class__.__name__}({','.join([repr(arg) for arg in self.__arguments__()])})"


class FHIRPathOperator(FHIRPathNode, ABC):
    """
    Abstract base class representing a FHIRPath operator.
    """

    operator: str = ""

    def __init__(
        self,
        left: FHIRPathNode | FHIRPathCollection,
        right: FHIRPathNode | FHIRPathCollection,
    ):
        self.left = left
        self.right = right

    def _evaluate_operand(
        self,
        operand: FHIRPathNode | FHIRPathCollection,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
        singleton: bool = True,
    ) -> Any | None:
        """
        Evaluates an operand within the given context.

        Args:
            operand (FHIRPathNode | FHIRPathCollection): The operand to evaluate.
            collection (FHIRPathCollection): The context collection used for evaluation.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            Any | None: The value of the operand, or None if the operand evaluates to an empty collection
                or, for a singleton operand, to a FHIR primitive without a value.
        """
        # Evaluate the operand within the given context.
        if isinstance(operand, FHIRPathNode):
            operand_collection = operand.evaluate(collection, environment)
        else:
            operand_collection = operand
        if singleton:
            operand_collection = operand_collection.with_values()

        if len(operand_collection) == 0:
            return None
        if len(operand_collection) > 1:
            if singleton:
                raise FHIRPathRuntimeError(
                    "Operand must be an empty or singleton collection."
                )
            return operand_collection
        return operand_collection._items[0].typed_value

    def _evaluate_left_and_right(
        self,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
        singleton: bool = True,
    ) -> tuple[Any | None, Any | None]:
        """
        Evaluates the boolean values of two FHIRPath expressions or collections within a given context.

        Args:
            left (FHIRPathNode | FHIRPathCollection): The left operand, which can be a FHIRPath expression or a collection.
            right (FHIRPathNode | FHIRPathCollection): The right operand, which can be a FHIRPath expression or a collection.
            collection (FHIRPathCollection): The context collection used for evaluation.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            tuple[Any | None, Any | None]: A tuple containing the values of the left and right operands.
                Each value is of type Any or None if the operand cannot be evaluated.
        """
        # Important, we create local copies of the environment to avoid mutating the original one during evaluation.
        left = self._evaluate_operand(
            self.left, collection, environment.copy(), singleton
        )
        right = self._evaluate_operand(
            self.right, collection, environment.copy(), singleton
        )
        return left, right

    def __str__(self):
        return f"{self.left} {self.operator} {self.right}"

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


class EmptyCollection(FHIRPathNode):
    """
    A class representing an empty collection in FHIRPath.
    """

    def __str__(self):
        return "{}"

    def evaluate(
        self,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> FHIRPathCollection:
        return FHIRPathCollection([])


class Literal(FHIRPathNode):
    """
    A class representation of a constant literal value in the FHIRPath.

    Attributes:
        value (Any): The literal value to be represented.
    """

    def __init__(self, value: Any):
        self.value = value

    def evaluate(
        self,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> FHIRPathCollection:
        """
        Simply returns the input collection.

        Args:
            collection (FHIRPathCollection): The collection of values to be evaluated.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The collection containing the literal value.
        """
        from fhircraft.fhir.path.engine.literals import Boolean

        value = (
            self.value.to_python() if isinstance(self.value, Boolean) else self.value
        )
        return FHIRPathCollection([FHIRPathCollectionItem(value)])

    def __str__(self):
        from fhircraft.fhir.resources.base import FHIRPrimitiveModel
        from fhircraft.fhir.path.engine.literals import Date, DateTime, Long, Time

        _value = (
            self.value.value
            if isinstance(self.value, FHIRPrimitiveModel)
            else self.value
        )

        if isinstance(_value, DateTime):
            # A DateTime without time keeps its `T`, which tells it apart from a Date
            return f"@{_value}" + ("T" if _value.hour is None else "")
        elif isinstance(_value, Date):
            return f"@{_value}"
        elif isinstance(_value, Time):
            return f"@T{_value}"
        elif isinstance(_value, bool):
            return "true" if _value else "false"
        elif isinstance(_value, Long):
            return f"{_value}L"
        elif isinstance(_value, str):
            escaped = _value.replace("\\", "\\\\").replace("'", "\\'")
            return f"'{escaped}'"
        elif isinstance(_value, (datetime.date, datetime.datetime, datetime.time)):
            return f"@{_value}"
        else:
            return str(_value)

    def __repr__(self):
        return "Literal(%r)" % (self.value,)

    def __eq__(self, other):
        return isinstance(other, Literal) and self.value == other.value

    def __hash__(self):
        return hash(("literal", self.value))


def _fhir_type_code(spec: Any, type_name: str) -> str:
    """FHIR type code of a type-choice member: ``string`` for primitives, ``Quantity`` otherwise."""
    from fhircraft.fhir.resources.base.primitives import FHIRPrimitiveModel

    member = spec._classes.get(type_name)
    if isinstance(member, type) and issubclass(member, FHIRPrimitiveModel):
        return type_name[0].lower() + type_name[1:]
    return type_name


def _display_type_name(model: type) -> str:
    """The FHIR type name of *model*, or its class name for backbone elements."""
    name = _type_name(model)
    return model.__name__ if name in (None, "BackboneElement", "Element") else name


def fhir_release(environment: FHIRPathEnvironment) -> str:
    """The FHIR release in the environment variable `%fhirRelease`, R4 (with a warning) if absent or unsupported."""
    from fhircraft import SUPPORTED_FHIR_RELEASES

    release = environment.get("%fhirRelease")
    if isinstance(release, FHIRPathCollectionItem):
        release = release.value
    if not release:
        warnings.warn(
            "No %fhirRelease found in environment. Defaulting to R4 for type resolution.",
            FHIRPathWarning,
            stacklevel=3,
        )
        return "R4"
    if release not in SUPPORTED_FHIR_RELEASES:
        warnings.warn(
            f"Unsupported %fhirRelease '{release}' found in environment. Defaulting to R4 for type resolution.",
            FHIRPathWarning,
            stacklevel=3,
        )
        return "R4"
    return release


#: The types of the System namespace, by name, as the Python types of their values.
_SYSTEM_TYPES: dict[str, type] = {
    "Boolean": bool,
    "String": str,
    "Integer": int,
    "Long": int,
    "Decimal": System.Decimal,
    "Date": System.Date,
    "DateTime": System.DateTime,
    "Time": System.Time,
    "Quantity": System.Quantity,
}


def _root_accessor(value: Any, environment: FHIRPathEnvironment) -> RootAccessor:
    """Entry accessor for *value*; raw resource mappings get their FHIR model if the release is known."""
    model = None
    if isinstance(value, dict) and "resourceType" in value:
        release = environment.get("%fhirRelease", None)
        if isinstance(release, FHIRPathCollectionItem):
            release = release.value
        model = mapping_model_for(value, release)
    return RootAccessor(value, model=model)


class Element(FHIRPathNode):
    """
    A class representing an element in a FHIRPath, used for navigating and manipulating FHIR resources.

    Attributes:
        name (str): The name of the element.
    """

    def __init__(self, name: "str | Literal | FHIRPrimitiveModel"):
        if isinstance(name, Literal) or getattr(name, "_type", None) == "string":
            name = str(name)
        if not isinstance(name, str):
            raise FHIRPathException(
                "Element() argument must be a string, got %r" % (type(name).__name__,)
            )
        self.name = name

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """Navigate to the child element named `self.name` of every input item.

        The accessors of the addressed element are retained in the result's
        `targets` even when the element is absent, so the location stays
        writable.

        Raises:
            FHIRPathEvaluationError: If the element is a typed name of a type-choice
                element (`Observation.valueQuantity`), which FHIRPath for FHIR does
                not allow, unless typed names are allowed (configuration option
                `fhirpath_typed_choice_names`).
            FHIRPathEvaluationError: If the type of every input item defines no
                element of that name (`Patient.namexyz`), unless unknown elements
                are allowed (configuration option `fhirpath_unknown_elements`).
                Items of unknown type (untyped mappings, objects, the results of
                `children()`, `descendants()` and `repeat()`) and elements declared
                as an abstract resource (`Bundle.entry.resource`) are not checked.
                An empty input is checked against the types a type cast declares
                for it (`(Observation.value as Period).unit`).
        """
        parents = [
            item.accessor or _root_accessor(item.value, environment)
            for item in collection._items
            if item.value is not None
        ]
        if not parents:
            parents = [t for t in _targets_of(collection)]
        items: list[FHIRPathCollectionItem] = []
        targets: list = []
        for parent in parents:
            accessor = parent.child(self.name)
            if accessor is None:
                continue
            typed_choice = accessor.typed_choice
            if typed_choice is not None and not typed_choice_names_allowed():
                spec, type_name = typed_choice
                raise FHIRPathEvaluationError(
                    f"'{accessor.canonical_path}': FHIRPath addresses the type choice "
                    f"element {spec.base}[x] by its base name. Use "
                    f"'{spec.base}.ofType({_fhir_type_code(spec, type_name)})' instead "
                    f"of '{self.name}', or set the configuration option "
                    f"fhirpath_typed_choice_names to allow typed names."
                )
            targets.append(accessor)
            value = accessor.element_value()
            if isinstance(value, list):
                for index, child in enumerate(value):
                    child_accessor = accessor.at(index)
                    if child is None:
                        child = child_accessor.valueless_primitive()
                    if child is not None:
                        items.append(FHIRPathCollectionItem(child, child_accessor))
            elif value is not None:
                items.append(FHIRPathCollectionItem(value, accessor))
        # An element no type defines holds no values; only then is it worth checking.
        if (
            not items
            and parents
            and not unknown_elements_allowed()
            and all(parent.lacks(self.name) for parent in parents)
        ):
            type_names = sorted(
                {
                    _display_type_name(model)
                    for parent in parents
                    for model in parent.value_types()
                }
            )
            raise FHIRPathEvaluationError(
                f"'{parents[0].canonical_path}': {' | '.join(type_names)} has no "
                f"element '{self.name}'."
            )
        declared_types = collection.declared_types
        if (
            not parents
            and declared_types
            and not unknown_elements_allowed()
            and models_lack(declared_types, self.name)
        ):
            type_names = sorted({_display_type_name(model) for model in declared_types})
            raise FHIRPathEvaluationError(
                f"{' | '.join(type_names)} has no element '{self.name}'."
            )
        return FHIRPathCollection(items, targets=targets)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Element({self.name})"

    def __eq__(self, other):
        return isinstance(other, Element) and self.name == other.name

    def __hash__(self):
        return hash(self.name)


class Invocation(FHIRPathNode):
    """
    A class representing an invocation in the context of FHIRPath evaluation
    indicated by two dot-separated identifiers `<left>.<right>`.

    Attributes:
        left (FHIRPathNode): The left-hand side FHIRPath segment of the invocation.
        right (FHIRPathNode): The right-hand side  FHIRPath segment of the invocation.
    """

    def __init__(self, left: FHIRPathNode, right: FHIRPathNode):
        self.left = left
        self.right = right

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Performs the evaluation of the Invocation by applying the left-hand side FHIRPath segment on the given collection to obtain a parent collection.
        Then, the right-hand side FHIRPath segment is applied on the parent collection to derive the child collection.

        Args:
            collection (FHIRPathCollection): The collection on which the evaluation is performed.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The resulting child collection after the evaluation process.
        """
        parent_collection = self.left.evaluate(collection, environment)
        result = self.right.evaluate(parent_collection, environment)
        if parent_collection.unordered and not result.unordered:
            # What derives from an unordered collection has no defined order either.
            return FHIRPathCollection(result, unordered=True)
        return result

    def __eq__(self, other):
        return (
            isinstance(other, Invocation)
            and self.left == other.left
            and self.right == other.right
        )

    def __str__(self):
        from fhircraft.fhir.path.engine.subsetting import Index

        if isinstance(self.right, Index):
            return "%s%s" % (self.left, self.right)
        return "%s.%s" % (self.left, self.right)

    def __repr__(self):
        return "%s(%s, %s)" % (self.__class__.__name__, self.left, self.right)

    def __hash__(self):
        return hash((self.left, self.right))


class This(FHIRPathNode):
    """
    The current input collection, used internally rather than for FHIRPath `$this`.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Simply returns the input collection.

        Args:
            collection (FHIRPathCollection): The collection of items to be evaluated.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            collection (FHIRPathCollection): The output collection.
        """
        return collection

    def __str__(self):
        return ""

    def __repr__(self):
        return "This()"

    def __eq__(self, other):
        return isinstance(other, This)

    def __hash__(self):
        return hash("")


class RootElement(FHIRPathNode):
    """
    A class representing the root of a FHIRPath, i.e. the top-most segment of the FHIRPath
    whose collection has no parent associated.

    Attributes:
        type (str): The expected FHIR resource type of the root element, by default.
    """

    def __init__(self, type: str = "Resource"):
        self.type = type

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Evaluate the input collection to assert that the entries are valid FHIR resources of the given type.

        Args:
            collection (FHIRPathCollection): The collection of items to be evaluated.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            collection (FHIRPathCollection): The same collection after validation.
        """
        for resource in collection:
            # Check if resource is of valid type
            if (
                isinstance(resource, dict)
                and (
                    "resourceType" not in resource
                    or not resource["resourceType"] == self.type
                )
            ) or (
                not isinstance(resource, dict)
                and (not hasattr(resource, "_type") or not resource._type == self.type)
            ):
                raise FHIRPathException(
                    f"Root element must be a valid FHIR resource of type {self.type}."
                )
        return collection

    def __str__(self):
        return self.type

    def __repr__(self):
        return f'RootElement("{self.type}")'

    def __eq__(self, other):
        return isinstance(other, RootElement) and self.type == other.type

    def __hash__(self):
        return hash(self.type)


class TypeSpecifier(FHIRPathNode):
    """
    A type specifier is an identifier that must resolve to the name of a type in a model.
    Type specifiers can have qualifiers, e.g. FHIR.Patient, where the qualifier is the name of the model.

    Attributes:
        specifier (str): The type specifier string.
        namespace (Optional[str]): The namespace of the type specifier, by default "FHIR".
    """

    def __init__(self, specifier: str):
        if "." in specifier:
            namespace, specifier = specifier.split(".", 1)
        else:
            namespace = None
        self.specifier: str = specifier
        self.namespace: str | None = namespace

    def resolve(self, environment: FHIRPathEnvironment) -> tuple[str, type | None]:
        """
        Resolve the type specifier to its namespace and type.

        FHIR type names are case-sensitive (`boolean` is a FHIR type, `Boolean` is not) and are
        resolved for the FHIR release in the environment variable `%fhirRelease` (R4, with a
        warning, if it is absent or unsupported). An unqualified name is searched in the FHIR
        model first and then in the System model.

        Args:
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            tuple[str, type | None]: The namespace (`'FHIR'` or `'System'`) and the type: a FHIR
                model class, or the Python type of System values. A name the System namespace does
                not define resolves to `None`, a type no value has.

        Raises:
            FHIRPathEvaluationError: If the namespace is unknown, or the FHIR namespace, searched
                first or alone, does not define the name and neither does the System namespace.
        """
        if self.namespace not in (None, "FHIR", "System"):
            raise FHIRPathEvaluationError(
                f"Unknown namespace '{self.namespace}' for type specifier '{self.specifier}'"
            )
        if self.namespace in (None, "FHIR"):
            fhir_type = self._resolve_fhir_type(environment)
            if fhir_type is not None:
                return "FHIR", fhir_type
            if self.namespace == "FHIR":
                raise FHIRPathEvaluationError(
                    f"Unknown type specifier '{self.specifier}' in FHIR namespace"
                )
        system_type = _SYSTEM_TYPES.get(self.specifier)
        if system_type is None and self.namespace is None:
            raise FHIRPathEvaluationError(f"Unknown type specifier '{self.specifier}'")
        return "System", system_type

    def _resolve_fhir_type(self, environment: FHIRPathEnvironment) -> type | None:
        """The FHIR model class named by the specifier, matched case-sensitively, if any."""
        from fhircraft.fhir.resources.base.primitives import FHIRPrimitiveModel
        from fhircraft.fhir.resources.datatypes.registry import get_fhir_type

        model = get_fhir_type(
            self.specifier, fhir_release(environment), fail_if_not_found=False
        )
        if model is None:
            return None
        # The registry also resolves the Python class names of primitives (`Boolean`)
        # and other names case-insensitively; FHIRPath type names are case-sensitive.
        if getattr(model, "_type", None) == self.specifier or (
            model.__name__ == self.specifier
            and not issubclass(model, FHIRPrimitiveModel)
        ):
            return model
        return None

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Resolve the type specifier (see `resolve`) to the type it names.

        Args:
            collection (FHIRPathCollection): The input collection (unused).
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            collection (FHIRPathCollection): The resolved type, or an empty collection for a name the
                System namespace does not define.
        """
        _, resolved_type = self.resolve(environment)
        if resolved_type is None:
            return FHIRPathCollection()
        return FHIRPathCollection([FHIRPathCollectionItem(value=resolved_type)])

    def __str__(self):
        return (
            self.namespace + "." + self.specifier if self.namespace else self.specifier
        )

    def __repr__(self):
        return (
            f'TypeSpecifier("{self.namespace}.{self.specifier}")'
            if self.namespace
            else f'TypeSpecifier("{self.specifier}")'
        )

    def __eq__(self, other):
        return (
            isinstance(other, TypeSpecifier)
            and self.namespace == other.namespace
            and self.specifier == other.specifier
        )

    def __hash__(self):
        return hash((self.namespace, self.specifier))
