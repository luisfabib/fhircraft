"""Unit tests for FHIRPathEnvironment (internal engine component)."""

import pytest

from fhircraft.fhir.path.environment import FHIRPathEnvironment, FHIRPathEvaluationError

# ---------------------------------------------------------------------------
# __init__ / construction
# ---------------------------------------------------------------------------


def test___init____empty_creation():
    """Creating an empty environment should have no variables in either namespace."""
    env = FHIRPathEnvironment()
    assert len(env._environmental) == 0
    assert len(env._contextual) == 0


def test___init____none_defaults_to_empty():
    """Passing None for both dicts should produce an empty environment."""
    env = FHIRPathEnvironment(environmental=None, contextual=None)
    assert len(env) == 0


def test_empty__returns_clean_instance():
    """Empty classmethod should create a new, empty instance."""
    env = FHIRPathEnvironment.empty()
    assert len(env) == 0


def test_empty__returns_new_instance_each_call():
    """Each call to empty() should produce a distinct object."""
    assert FHIRPathEnvironment.empty() is not FHIRPathEnvironment.empty()


def test_from_environmental__populates_environmental_namespace():
    """Factory method should wrap keyword arguments into the environmental namespace."""
    env = FHIRPathEnvironment.from_environmental(
        resource="Patient",
        role="admin",
    )
    assert len(env._environmental) == 2
    assert len(env._contextual) == 0
    assert "%resource" in env._environmental
    assert "%role" in env._environmental


def test_from_environmental__leaves_contextual_empty():
    """Factory method should never touch the contextual namespace."""
    env = FHIRPathEnvironment.from_environmental(resource="Patient")
    assert len(env._contextual) == 0


# ---------------------------------------------------------------------------
# set_environmental
# ---------------------------------------------------------------------------


def test_set_environmental__mutates_in_place():
    """set_environmental should mutate the environment in place."""
    env = FHIRPathEnvironment()
    env.set_environmental("%var", "value")
    assert env._environmental["%var"] == "value"


def test_set_environmental__adds_prefix_if_missing():
    """Unprefixed keys should get the % prefix added automatically."""
    env = FHIRPathEnvironment()
    env.set_environmental("resource", "Patient")
    assert "%resource" in env._environmental
    assert "resource" not in env._environmental


def test_set_environmental__preserves_existing_prefix():
    """An existing % prefix should be preserved, not doubled."""
    env = FHIRPathEnvironment()
    env.set_environmental("%resource", "Patient")
    assert "%resource" in env._environmental
    assert "%%resource" not in env._environmental


def test_set_environmental__does_not_touch_contextual_namespace():
    """Setting an environmental var should not pollute the contextual namespace."""
    env = FHIRPathEnvironment()
    env.set_environmental("%var", "value")
    assert len(env._contextual) == 0


def test_set_environmental__overwrites_previous_value():
    """Setting the same key twice should overwrite the earlier value."""
    env = FHIRPathEnvironment()
    env.set_environmental("%var", "first")
    env.set_environmental("%var", "second")
    assert env.get("%var") == "second"


# ---------------------------------------------------------------------------
# set_contextual
# ---------------------------------------------------------------------------


def test_set_contextual__mutates_in_place():
    """set_contextual should mutate the environment in place."""
    env = FHIRPathEnvironment()
    env.set_contextual("$var", "value")
    assert env._contextual["$var"] == "value"


def test_set_contextual__adds_prefix_if_missing():
    """Unprefixed keys should get the $ prefix added automatically."""
    env = FHIRPathEnvironment()
    env.set_contextual("this", "Value")
    assert "$this" in env._contextual
    assert "this" not in env._contextual


def test_set_contextual__preserves_existing_prefix():
    """An existing $ prefix should be preserved, not doubled."""
    env = FHIRPathEnvironment()
    env.set_contextual("$this", "Value")
    assert "$this" in env._contextual
    assert "$$this" not in env._contextual


def test_set_contextual__does_not_touch_environmental_namespace():
    """Setting a contextual var should not pollute the environmental namespace."""
    env = FHIRPathEnvironment()
    env.set_contextual("$var", "value")
    assert len(env._environmental) == 0


# ---------------------------------------------------------------------------
# Namespace separation
# ---------------------------------------------------------------------------


def test_namespaces__same_name_different_prefixes_coexist():
    """Variables with the same name but different prefixes should coexist."""
    env = FHIRPathEnvironment()
    env.set_environmental("%var", "env_value")
    env.set_contextual("$var", "ctx_value")

    assert env.get("%var") == "env_value"
    assert env.get("$var") == "ctx_value"


# ---------------------------------------------------------------------------
# get()
# ---------------------------------------------------------------------------


def test_get_environmental__raises_FHIRPathEvaluationError_when_missing():
    """Missing variables should raise a FHIRPathEvaluationError with a helpful message."""
    env = FHIRPathEnvironment()
    with pytest.raises(FHIRPathEvaluationError, match="not found"):
        env.get("%missing")


def test_get_contextual__raises_FHIRPathEvaluationError_when_missing():
    """Missing variables should raise a FHIRPathEvaluationError with a helpful message."""
    env = FHIRPathEnvironment()
    with pytest.raises(FHIRPathEvaluationError, match="not found"):
        env.get("$missing")


def test_missing_variable_error_does_not_expose_values():
    env = FHIRPathEnvironment.from_environmental(resource={"secret": "sensitive-data"})
    env.set_contextual("this", "context-secret")
    with pytest.raises(FHIRPathEvaluationError) as error:
        env.get("%missing")
    assert "%missing" in str(error.value)
    assert "sensitive-data" not in str(error.value)
    with pytest.raises(FHIRPathEvaluationError) as error:
        env.get("$missing")
    assert "$missing" in str(error.value)
    assert "context-secret" not in str(error.value)


def test_update_environmental_skip_if_present_normalizes_names():
    env = FHIRPathEnvironment.from_environmental(foo="original")
    env.update_environmental(skip_if_present=True, foo="replacement", bar="new")
    assert env.get("%foo") == "original"
    assert env.get("%bar") == "new"


def test_with_fhir_environment_preserves_explicit_values():
    env = FHIRPathEnvironment.from_environmental(fhirRelease="R5", resource="provided")
    result = env.with_fhir_environment("primitive")
    assert result.get("%fhirRelease") == "R5"
    assert result.get("%resource") == "provided"
    assert "%context" not in env


def test_with_fhir_environment_preserves_explicit_none_and_normalized_names():
    env = FHIRPathEnvironment.from_environmental(resource=None, ucum=None)
    env.update_environmental(skip_if_present=True, **{"%resource": "replacement"})
    result = env.with_fhir_environment({"resourceType": "Patient", "id": "p"})
    assert result.get("%resource") is None
    assert result.get("%ucum") is None
    assert result.get("%rootResource")["id"] == "p"


@pytest.mark.parametrize(
    "key, expected",
    [
        ("%ucum", "http://unitsofmeasure.org"),
        ("%loinc", "http://loinc.org"),
        ("%sct", "http://snomed.info/sct"),
    ],
)
def test_with_fhir_environment__defines_code_system_urls(key, expected):
    result = FHIRPathEnvironment().with_fhir_environment("primitive")
    assert result.get(key) == expected


def test_with_fhir_environment__preserves_explicit_code_system_urls():
    env = FHIRPathEnvironment.from_environmental(loinc="custom-loinc", sct="custom-sct")
    result = env.with_fhir_environment("primitive")
    assert result.get("%loinc") == "custom-loinc"
    assert result.get("%sct") == "custom-sct"


# ---------------------------------------------------------------------------
# Delimited names and dynamic %vs-[name] / %ext-[name] variables
# ---------------------------------------------------------------------------


def test_get_environmental__resolves_delimited_names():
    env = FHIRPathEnvironment.from_environmental(sct="http://snomed.info/sct")
    assert env.get("%`sct`") == "http://snomed.info/sct"


def test_set_environmental__strips_delimiters_from_names():
    env = FHIRPathEnvironment()
    env.set_environmental("%`my var`", 1)
    assert env.get("%`my var`") == 1
    assert "%my var" in env


def test_delete_environmental__strips_delimiters_from_names():
    env = FHIRPathEnvironment.from_environmental(foo=1)
    env.delete_environmental("%`foo`")
    assert "%foo" not in env


@pytest.mark.parametrize(
    "key, expected",
    [
        ("%vs-administrative-gender", "http://hl7.org/fhir/ValueSet/administrative-gender"),
        ("%`vs-administrative-gender`", "http://hl7.org/fhir/ValueSet/administrative-gender"),
        ("%ext-patient-birthTime", "http://hl7.org/fhir/StructureDefinition/patient-birthTime"),
        ("%`ext-patient-birthTime`", "http://hl7.org/fhir/StructureDefinition/patient-birthTime"),
    ],
)
def test_get_environmental__resolves_dynamic_value_set_and_extension_urls(key, expected):
    assert FHIRPathEnvironment().get(key) == expected


def test_get_environmental__explicit_value_overrides_dynamic_variable():
    env = FHIRPathEnvironment.from_environmental(**{"vs-gender": "custom-url"})
    assert env.get("%`vs-gender`") == "custom-url"


@pytest.mark.parametrize("key", ["%vs-", "%`ext-`", "%vsgender", "%other-gender"])
def test_get_environmental__raises_for_unresolvable_dynamic_names(key):
    with pytest.raises(FHIRPathEvaluationError, match="not found"):
        FHIRPathEnvironment().get(key)


def test_get_environmental__returns_default_for_unresolvable_names():
    assert FHIRPathEnvironment().get("%vs-", None) is None


# ---------------------------------------------------------------------------
# update_environmental / update_contextual
# ---------------------------------------------------------------------------


def test_update_environmental__sets_multiple_at_once():
    env = FHIRPathEnvironment()
    env.update_environmental(a=1, b=2, c=3)

    assert len(env._environmental) == 3
    assert env.get("%a") == 1
    assert env.get("%b") == 2
    assert env.get("%c") == 3


def test_update_contextual__sets_multiple_at_once():
    env = FHIRPathEnvironment()
    env.update_contextual(x=1, y=2, z=3)

    assert len(env._contextual) == 3
    assert env.get("$x") == 1
    assert env.get("$y") == 2
    assert env.get("$z") == 3


def test_update_contextual__prefix_accepted_in_kwarg_name():
    """Keyword names carrying an explicit $ prefix should not be double-prefixed."""
    env = FHIRPathEnvironment()
    env.update_contextual(**{"$this": 1})
    assert env.get("$this") == 1


# ---------------------------------------------------------------------------
# delete_environmental / delete_contextual
# ---------------------------------------------------------------------------


def test_delete_environmental__removes_specific_var():
    env = FHIRPathEnvironment()
    env.update_environmental(a=1, b=2, c=3)

    env.delete_environmental("%b")
    assert len(env._environmental) == 2
    with pytest.raises(FHIRPathEvaluationError):
        env.get("%b")


def test_delete_environmental__nonexistent_is_noop():
    env = FHIRPathEnvironment()
    env.delete_environmental("%nonexistent")  # should not raise
    assert len(env._environmental) == 0


def test_delete_contextual__removes_specific_var():
    env = FHIRPathEnvironment()
    env.update_contextual(x=1, y=2, z=3)

    env.delete_contextual("$y")
    assert len(env._contextual) == 2
    with pytest.raises(FHIRPathEvaluationError):
        env.get("$y")


def test_delete_contextual__nonexistent_is_noop():
    env = FHIRPathEnvironment()
    env.delete_contextual("$nonexistent")  # should not raise
    assert len(env._contextual) == 0


# ---------------------------------------------------------------------------
# clear_environmental / clear_contextual
# ---------------------------------------------------------------------------


def test_clear_environmental__removes_only_environmental():
    env = FHIRPathEnvironment()
    env.update_environmental(a=1, b=2)
    env.update_contextual(x=1, y=2)

    env.clear_environmental()
    assert len(env._environmental) == 0
    assert len(env._contextual) == 2  # contextual untouched


def test_clear_contextual__removes_only_contextual():
    env = FHIRPathEnvironment()
    env.update_environmental(a=1, b=2)
    env.update_contextual(x=1, y=2)

    env.clear_contextual()
    assert len(env._environmental) == 2  # environmental untouched
    assert len(env._contextual) == 0


# ---------------------------------------------------------------------------
# with_context
# ---------------------------------------------------------------------------


def test_with_context__returns_new_instance():
    env = FHIRPathEnvironment.from_environmental(resource="Patient")
    child = env.with_context(item="Value", index=0)
    assert child is not env


def test_with_context__sets_this_and_index():
    env = FHIRPathEnvironment()
    child = env.with_context(item={"id": 1}, index=2)

    assert child.get("$this") == {"id": 1}
    assert child.get("$index") == 2


def test_with_context__does_not_mutate_parent():
    env = FHIRPathEnvironment()
    child = env.with_context(item="Value", index=0)

    assert "$this" not in env._contextual
    assert "$index" not in env._contextual
    assert "$this" in child._contextual
    assert "$index" in child._contextual


def test_with_context__chains_for_nested_traversal():
    """Building traversal levels from prior levels, not the original env."""
    env = FHIRPathEnvironment.from_environmental(resource="Patient")

    level1 = env.with_context(item={"name": "Alice"}, index=0)
    level2 = level1.with_context(item={"given": ["Alice"]}, index=0)

    assert level1.get("$index") == 0
    assert level2.get("$index") == 0
    with pytest.raises(FHIRPathEvaluationError):
        env.get("$this")
