__all__ = [
    "EnvironmentVariable",
    "ContextualThis",
    "ContextualIndex",
    "ContextualTotal",
]

from fhircraft.fhir.path.collection import FHIRPathCollectionItem
from fhircraft.fhir.path.engine.core import (
    FHIRPathNode,
    FHIRPathCollection,
)
from fhircraft.fhir.path.environment import (
    FHIRPathEnvironment,
    FHIRPATH_ENV_PREFIX,
    FHIRPATH_CONTEXT_PREFIX,
)
from fhircraft.exceptions import FHIRPathEvaluationError, FHIRPathException


class FHIRPathVariable(FHIRPathNode):
    """
    Abstract class for FHIRPath contextual and environmental variables

    Attributes:
        variable (str): The name of the variable.
    """

    variable: str

    def __str__(self):
        return self.variable

    def __repr__(self):
        return self.__class__.__name__ + "()"

    def __eq__(self, other):
        return isinstance(other, self.__class__)

    def __hash__(self):
        return hash(self.variable)

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Evaluates the environmental or contextual variable within the given environment.

        Args:
            collection (FHIRPathCollection): The collection of items to be evaluated.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            collection (FHIRPathCollection): A list of FHIRPathCollectionItem instances after evaluation.
        """
        value = environment.get(self.variable)
        if value is None:
            return FHIRPathCollection()
        if isinstance(value, FHIRPathCollection):
            return value
        return FHIRPathCollection.wrap(value)


class EnvironmentVariable(FHIRPathVariable):
    """
    A class representation of a FHIRPath environmental variables such as `%context` and `%resource`.
    """

    def __init__(self, variable: str):
        if not variable.startswith(FHIRPATH_ENV_PREFIX):
            raise FHIRPathException(
                f"FHIRPath environment variable names must start with '{FHIRPATH_ENV_PREFIX}', got '{variable}'"
            )
        self.variable = variable


class ContextualVariable(FHIRPathNode):
    """
    A base class for FHIRPath contextual variables such as `$this`, `$index`, and `$total`.
    """

    variable: str

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Evaluates the contextual variable within the given environment.

        Args:
            collection (FHIRPathCollection): The collection of items to be evaluated.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            collection (FHIRPathCollection): A list of FHIRPathCollectionItem instances after evaluation.
        """
        value = environment.get(self.variable)
        if value is None:
            return FHIRPathCollection()
        if isinstance(value, FHIRPathCollection):
            return value
        return FHIRPathCollection([FHIRPathCollectionItem.wrap(value)])

    def __str__(self):
        return self.variable

    def __repr__(self):
        return self.__class__.__name__ + "()"

    def __eq__(self, other):
        return isinstance(other, self.__class__)

    def __hash__(self):
        return hash(self.variable)


class ContextualThis(ContextualVariable):
    """
    A class representation of the FHIRPath `$this` operator used to represent
    the item from the input collection currently under evaluation.
    """

    variable = "$this"

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Evaluates the contextual variable within the given environment. For `$this`, if the variable is not defined in the current context
        it returns the current collection being evaluated (for compatibility with the FHIR restricted subset where `$this` can refer to
        any element that has focus).

        Args:
            collection (FHIRPathCollection): The collection of items to be evaluated.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            collection (FHIRPathCollection): A list of FHIRPathCollectionItem instances after evaluation.
        """
        try:
            value = environment.get(self.variable)
            if value is None:
                return FHIRPathCollection()
            if isinstance(value, FHIRPathCollection):
                return value
            return FHIRPathCollection([FHIRPathCollectionItem.wrap(value)])

        except FHIRPathEvaluationError:
            return collection


class ContextualIndex(ContextualVariable):
    """
    A class representation of the FHIRPath `$index` operator used to represent
    the index of an item in the input collection currently under evaluation.
    """

    variable = "$index"


class ContextualTotal(ContextualVariable):
    """
    A class representation of the FHIRPath `$total` operator used to represent
    an aggregated value over a collection within a context.
    """

    variable = "$total"
