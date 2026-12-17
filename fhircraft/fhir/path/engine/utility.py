"""The utility module contains the object representations of the utility FHIRPath functions."""

import datetime
import logging
from typing import Optional

from fhircraft.exceptions import FHIRPathEvaluationError
from fhircraft.fhir.path.engine.core import (
    FHIRPathNode,
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathFunction,
    Literal,
)
from fhircraft.fhir.path.engine.filtering import Select
from fhircraft.fhir.path.engine.literals import Date, DateTime, Time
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
]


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
            [FHIRPathCollectionItem(DateTime(value_datetime=now))]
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
            [FHIRPathCollectionItem(Time(value_time=datetime.datetime.now().time()))]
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
            [FHIRPathCollectionItem(Date(value_date=datetime.datetime.now().date()))]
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
