from fhircraft.fhir.path.collection import FHIRPathCollection
from fhircraft.fhir.path.engine.core import FHIRPathCollectionItem
from fhircraft.fhir.path.patch import FHIRPatch
from fhircraft.fhir.path.utils import parse_fhirpath
from fhircraft.fhir.path.environment import FHIRPathEnvironment


class FHIRPathMixin:
    """
    Adds a FHIRPath interface to a model.

    - ``model.query(expression)`` returns the matching values as a list.
    - ``model.patch.<operation>(expression, ...)`` modifies the model through
      FHIRPath-addressed patch operations (see `FHIRPatch`).
    """

    def _generate_fhirpath_environment(self) -> FHIRPathEnvironment:
        environment = FHIRPathEnvironment.empty()
        if release := getattr(self, "_fhir_release", None):
            environment.update_environmental(fhirRelease=release)
        return environment

    def query(self, expression: str, **environment_variables) -> FHIRPathCollection:
        """
        Evaluate a FHIRPath expression against this model.

        Args:
            expression: FHIRPath expression to evaluate.
            environment_variables: FHIRPath environment variables passed by name, without their ``%`` prefixes.

        Returns:
            The values matched by the expression; empty list if there are none.
        """
        environment = self._generate_fhirpath_environment()
        environment.update_environmental(**environment_variables)
        return parse_fhirpath(expression)._evaluate_wrapped(self, environment)

    @property
    def patch(self) -> FHIRPatch:
        """FHIRPath-addressed patch operations: add, insert, replace, delete, move."""
        return FHIRPatch(self)
