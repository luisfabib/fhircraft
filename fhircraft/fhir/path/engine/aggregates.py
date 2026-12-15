"""
FHIRPath supports a general-purpose aggregate function to enable the calculation of aggregates such as sum, min, and max to be expressed
"""

__all__ = [
    "Aggregate",
]

from typing import Any
from fhircraft.fhir.path.engine.core import (
    Literal,
    EmptyCollection,
    FHIRPathNode,
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathFunction,
)
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.utils import ensure_list


class Aggregate(FHIRPathFunction):
    """
    A representation of the FHIRPath [`aggregate()`](https://hl7.org/fhirpath/N1/#aggregateaggregator-expression-init-value-value) function.

    Args:
        expression (FHIRPathNode): The aggregator expression to be evaluated for each element of the input collection.
        init (FHIRPathCollection | None): Initial value for the $total variable, defaults to an empty collection if not provided.
    """

    def __init__(
        self,
        expression: FHIRPathNode,
        init: Literal | FHIRPathCollection | FHIRPathNode | None = None,
    ):
        self.expression = expression
        if init is None:
            self.init = None
        else:
            if not isinstance(init, FHIRPathNode):
                init = Literal(init)
            self.init = init

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Performs general-purpose aggregation by evaluating the aggregator expression for each element of the input collection.
        Within this expression, the standard iteration variables of $this and $index can be accessed, but also a $total aggregation variable.

        The value of the $total variable is set to init, or empty ({ }) if no init value is supplied, and is set to the result of
        the aggregator expression after every iteration.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        local_environment = environment.copy()
        # Get the initial value for the $total variable
        if self.init:
            initial = self._evaluate_argument(
                self.init, collection, local_environment
            ).single()
        else:
            initial = FHIRPathCollection()
            # If the input collection is empty, return an empty collection
            if not collection:
                return FHIRPathCollection()
        local_environment.set_contextual("$total", initial)
        for index, item in enumerate(collection):
            # Set up the environment for evaluating the expression
            local_environment = local_environment.with_context(item, index)

            # Update the total variable for the next iteration
            local_environment.set_contextual(
                "$total",
                self.expression.evaluate(
                    FHIRPathCollection([item]), environment=local_environment
                ).single(),
            )
        result = local_environment.get("$total")
        if result is None:
            return FHIRPathCollection()
        return FHIRPathCollection([result])
