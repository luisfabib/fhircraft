from fhircraft.exceptions import FHIRPathEvaluationError
from fhircraft.fhir.path.collection import FHIRPathCollection
import pytest
from unittest.mock import patch
from fhircraft.fhir.path.engine.core import (
    EmptyCollection,
    FHIRPathCollectionItem,
    FHIRPathException,
    Literal,
)
from fhircraft.fhir.path.engine.environment import EnvironmentVariable
from fhircraft.fhir.path.engine.strings import *
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.resources.datatypes.R4.primitive import String as FHIRString

env = FHIRPathEnvironment.empty()


# -------------
# StringManipulationFunction
# -------------


def test_string_manipulation_function_checks_singleton_collection():
    collection = [
        FHIRPathCollectionItem(value="mySubstringValue"),
        FHIRPathCollectionItem(value="mySubstringValue2"),
    ]
    with pytest.raises(FHIRPathException):
        IndexOf("Substring").evaluate(FHIRPathCollection(collection), env)


def test_string_manipulation_function_checks_type():
    collection = [FHIRPathCollectionItem(value=2)]
    with pytest.raises(FHIRPathException):
        IndexOf("Substring").evaluate(FHIRPathCollection(collection), env)


# -------------
# IndexOf
# -------------


def test_indexof_returns_empty_if_string_is_empty():
    collection = []
    result = IndexOf("").evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_indexof_returns_empty_if_substring_evaluates_to_empty_collection():
    collection = []
    result = IndexOf(EmptyCollection()).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_indexof__empty_substring_on_string_returns_empty_collection():
    collection = [FHIRPathCollectionItem(value="LogicalModel-Person")]
    result = IndexOf(EmptyCollection()).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_indexof_returns_correct_index_of_substring():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = IndexOf("Substring").evaluate(FHIRPathCollection(collection), env)
    assert result == [2]


def test_indexof_returns_correct_index_of_substring_with_fhirpath():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = IndexOf(EnvironmentVariable("%substring")).evaluate(
        FHIRPathCollection(collection),
        FHIRPathEnvironment.from_environmental(substring="Substring"),
    )
    assert result == [2]


def test_indexof_returns_zero_if_empty_substring():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = IndexOf("").evaluate(FHIRPathCollection(collection), env)
    assert result == [0]


def test_indexof_does_not_define_this():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    with patch(
        "fhircraft.fhir.path.engine.strings.Literal.evaluate",
        wraps=Literal("").evaluate,
    ) as mock_evaluate:
        IndexOf(Literal("")).evaluate(FHIRPathCollection(collection), env)
        mock_evaluate.assert_called()
        used_environment = mock_evaluate.call_args[0][1]
        assert isinstance(used_environment, FHIRPathEnvironment)
        assert "$this" not in used_environment


def test_indexof_string_representation():
    expression = IndexOf("Substring")
    assert str(expression) == "indexOf('Substring')"


def test_indexof_returns_correct_index_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = IndexOf("Substring").evaluate(FHIRPathCollection(collection), env)
    assert result == [2]


def test_indexof_returns_zero_if_empty_substring_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = IndexOf("").evaluate(FHIRPathCollection(collection), env)
    assert result == [0]


# -------------
# Substring
# -------------


def test_substring_returns_correct_index_of_substring_with_initial_index():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = Substring(2).evaluate(FHIRPathCollection(collection), env)
    assert result == ["SubstringValue"]


def test_substring_returns_correct_index_of_substring_with_initial_and_final_index():
    collection = [FHIRPathCollectionItem(value="abcdefg")]
    result = Substring(2, 11).evaluate(FHIRPathCollection(collection), env)
    assert result == ["cdefg"]


def test_substring_returns_correct_index_of_substring_with_initial_and_final_index_with_fhirpath():
    collection = [FHIRPathCollectionItem(value="abcdefg")]
    result = Substring(
        EnvironmentVariable("%start"), EnvironmentVariable("%length")
    ).evaluate(
        FHIRPathCollection(collection),
        FHIRPathEnvironment.from_environmental(start=2, length=4),
    )
    assert result == ["cdef"]


def test_substring_returns_correct_index_of_substring_returns_full_with_zero():
    collection = [FHIRPathCollectionItem(value="abcdefg")]
    result = Substring(0).evaluate(FHIRPathCollection(collection), env)
    assert result == ["abcdefg"]


def test_substring_returns_correct_index_of_substring_returns_only_beginning():
    collection = [FHIRPathCollectionItem(value="abcdefg")]
    result = Substring(0, 2).evaluate(FHIRPathCollection(collection), env)
    assert result == ["ab"]


def test_substring_returns_empty_if_start_is_negative():
    collection = [FHIRPathCollectionItem(value="abcdefg")]
    result = Substring(-1, 2).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_substring_returns_empty_string_for_negative_length():
    collection = [FHIRPathCollectionItem(value="abcdefg")]
    result = Substring(0, -1).evaluate(FHIRPathCollection(collection), env)
    assert result == [""]


def test_substring_returns_empty_string_for_zero_length():
    collection = [FHIRPathCollectionItem(value="abcdefg")]
    result = Substring(0, 0).evaluate(FHIRPathCollection(collection), env)
    assert result == [""]


def test_substring_returns_empty_if_start_out_of_bounds():
    collection = [FHIRPathCollectionItem(value="abcdefg")]
    result = Substring(100).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_substring_ignores_length_if_empty():
    collection = [FHIRPathCollectionItem(value="abcdefg")]
    result = Substring(4, EmptyCollection()).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == ["efg"]


def test_substring_returns_empty_if_start_is_empty():
    collection = [FHIRPathCollectionItem(value="abcdefg")]
    result = Substring(EmptyCollection(), 2).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == []


def test_substring_returns_empty_if_collection_is_empty():
    collection = []
    result = Substring(1, 2).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_substring_returns_correct_number_of_characters():
    collection = [FHIRPathCollectionItem(value="abcdefg")]
    result = Substring(1, 3).evaluate(FHIRPathCollection(collection), env)
    assert result == ["bcd"]


def test_substring_does_not_define_this():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    with patch(
        "fhircraft.fhir.path.engine.strings.Literal.evaluate", wraps=Literal(0).evaluate
    ) as mock_evaluate:
        Substring(0, 5).evaluate(FHIRPathCollection(collection), env)
        mock_evaluate.assert_called()
        used_environment = mock_evaluate.call_args[0][1]
        assert isinstance(used_environment, FHIRPathEnvironment)
        assert "$this" not in used_environment


def test_substring_string_representation():
    expression = Substring(2, 11)
    assert str(expression) == "substring(2, 11)"


def test_substring_returns_correct_value_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="abcdefg"))]
    result = Substring(1, 3).evaluate(FHIRPathCollection(collection), env)
    assert result == ["bcd"]


def test_substring_returns_full_string_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="abcdefg"))]
    result = Substring(0).evaluate(FHIRPathCollection(collection), env)
    assert result == ["abcdefg"]


# -------------
# StartsWith
# -------------


def test_startswith_returns_empty_if_empty():
    collection = []
    result = StartsWith("").evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_startswith_returns_true_if_starts_with_prefix():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = StartsWith("mySub").evaluate(FHIRPathCollection(collection), env)
    assert result == [True]


def test_startswith_returns_false_if_not_starts_with_prefix():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = StartsWith("yourSub").evaluate(FHIRPathCollection(collection), env)
    assert result == [False]


def test_startswith_returns_true_if_starts_with_prefix_with_fhirpath():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = StartsWith(EnvironmentVariable("%prefix")).evaluate(
        FHIRPathCollection(collection),
        FHIRPathEnvironment.from_environmental(prefix="mySub"),
    )
    assert result == [True]


def test_startswith_does_not_define_this():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    with patch(
        "fhircraft.fhir.path.engine.strings.Literal.evaluate",
        wraps=Literal("mySub").evaluate,
    ) as mock_evaluate:
        StartsWith("mySub").evaluate(FHIRPathCollection(collection), env)
        mock_evaluate.assert_called()
        used_environment = mock_evaluate.call_args[0][1]
        assert isinstance(used_environment, FHIRPathEnvironment)
        assert "$this" not in used_environment


def test_startswith_string_representation():
    expression = StartsWith("mySub")
    assert str(expression) == "startsWith('mySub')"


def test_startswith_returns_true_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = StartsWith("mySub").evaluate(FHIRPathCollection(collection), env)
    assert result == [True]


def test_startswith_returns_false_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = StartsWith("yourSub").evaluate(FHIRPathCollection(collection), env)
    assert result == [False]


# -------------
# EndsWith
# -------------


def test_endswith_returns_empty_if_empty():
    collection = []
    result = EndsWith("").evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_endswith_returns_true_if_ends_with_suffix():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = EndsWith("Value").evaluate(FHIRPathCollection(collection), env)
    assert result == [True]


def test_endswith_returns_false_if_not_ends_with_suffix():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = EndsWith("Values").evaluate(FHIRPathCollection(collection), env)
    assert result == [False]


def test_endswith_returns_true_if_ends_with_suffix_with_fhirpath():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = EndsWith(EnvironmentVariable("%suffix")).evaluate(
        FHIRPathCollection(collection),
        FHIRPathEnvironment.from_environmental(suffix="Value"),
    )
    assert result == [True]


def test_endswith_does_not_define_this():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    with patch(
        "fhircraft.fhir.path.engine.strings.Literal.evaluate",
        wraps=Literal("mySub").evaluate,
    ) as mock_evaluate:
        EndsWith("mySub").evaluate(FHIRPathCollection(collection), env)
        mock_evaluate.assert_called()
        used_environment = mock_evaluate.call_args[0][1]
        assert isinstance(used_environment, FHIRPathEnvironment)
        assert "$this" not in used_environment


def test_endswith_string_representation():
    expression = EndsWith("Value")
    assert str(expression) == "endsWith('Value')"


def test_endswith_returns_true_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = EndsWith("Value").evaluate(FHIRPathCollection(collection), env)
    assert result == [True]


def test_endswith_returns_false_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = EndsWith("Values").evaluate(FHIRPathCollection(collection), env)
    assert result == [False]


# -------------
# Contains
# -------------


def test_contains_returns_empty_if_empty():
    collection = []
    result = Contains("").evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_contains_returns_true_if_substring_contained():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = Contains("Substring").evaluate(FHIRPathCollection(collection), env)
    assert result == [True]


def test_contains_returns_false_if_not_substring_contained():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = Contains("Substrings").evaluate(FHIRPathCollection(collection), env)
    assert result == [False]


def test_contains_returns_true_if_substring_contained_with_fhirpath():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = Contains(EnvironmentVariable("%substring")).evaluate(
        FHIRPathCollection(collection),
        FHIRPathEnvironment.from_environmental(substring="Substring"),
    )
    assert result == [True]


def test_contains_does_not_define_this():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    with patch(
        "fhircraft.fhir.path.engine.strings.Literal.evaluate",
        wraps=Literal("mySub").evaluate,
    ) as mock_evaluate:
        Contains("mySub").evaluate(FHIRPathCollection(collection), env)
        mock_evaluate.assert_called()
        used_environment = mock_evaluate.call_args[0][1]
        assert isinstance(used_environment, FHIRPathEnvironment)
        assert "$this" not in used_environment


def test_contains_string_representation():
    expression = Contains("Substring")
    assert str(expression) == "contains('Substring')"


def test_contains_returns_true_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = Contains("Substring").evaluate(FHIRPathCollection(collection), env)
    assert result == [True]


def test_contains_returns_false_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = Contains("Substrings").evaluate(FHIRPathCollection(collection), env)
    assert result == [False]


# -------------
# Upper
# -------------


def test_upper_returns_empty_if_empty():
    collection = []
    result = Upper().evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_upper_returns_uppercase_string():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = Upper().evaluate(FHIRPathCollection(collection), env)
    assert result == ["MYSUBSTRINGVALUE"]


def test_upper_string_representation():
    expression = Upper()
    assert str(expression) == "upper()"


def test_upper_returns_uppercase_string_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = Upper().evaluate(FHIRPathCollection(collection), env)
    assert result == ["MYSUBSTRINGVALUE"]


# -------------
# Lower
# -------------


def test_lower_returns_empty_if_empty():
    collection = []
    result = Lower().evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_lower_returns_lowercase_string():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = Lower().evaluate(FHIRPathCollection(collection), env)
    assert result == ["mysubstringvalue"]


def test_lower_string_representation():
    expression = Lower()
    assert str(expression) == "lower()"


def test_lower_returns_lowercase_string_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = Lower().evaluate(FHIRPathCollection(collection), env)
    assert result == ["mysubstringvalue"]


# -------------
# Replace
# -------------


def test_replace_returns_empty_if_empty():
    collection = []
    result = Replace("", "").evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_replace_pattern():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = Replace("my", "your").evaluate(FHIRPathCollection(collection), env)
    assert result == ["yourSubstringValue"]


def test_replace_empty_substitution():
    collection = [FHIRPathCollectionItem(value="Patient/123")]
    result = Replace("Patient/", "").evaluate(FHIRPathCollection(collection), env)
    assert result == ["123"]


def test_replace_all_patterns():
    collection = [FHIRPathCollectionItem(value="mySubstringmyValue")]
    result = Replace("my", "your").evaluate(FHIRPathCollection(collection), env)
    assert result == ["yourSubstringyourValue"]


def test_replace_sorround_all_characters():
    collection = [FHIRPathCollectionItem(value="ab")]
    result = Replace("", "X").evaluate(FHIRPathCollection(collection), env)
    assert result == ["XaXbX"]


def test_replace_pattern_with_fhirpath():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = Replace(
        EnvironmentVariable("%pattern"), EnvironmentVariable("%replacement")
    ).evaluate(
        FHIRPathCollection(collection),
        FHIRPathEnvironment.from_environmental(pattern="my", replacement="your"),
    )
    assert result == ["yourSubstringValue"]


def test_replace_does_not_define_this():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    with patch(
        "fhircraft.fhir.path.engine.strings.Literal.evaluate",
        wraps=Literal("mySub").evaluate,
    ) as mock_evaluate:
        Replace("mySub", "yourSub").evaluate(FHIRPathCollection(collection), env)
        mock_evaluate.assert_called()
        used_environment = mock_evaluate.call_args[0][1]
        assert isinstance(used_environment, FHIRPathEnvironment)
        assert "$this" not in used_environment


def test_replace_string_representation():
    expression = Replace("my", "your")
    assert str(expression) == "replace('my', 'your')"


def test_replace_pattern_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = Replace("my", "your").evaluate(FHIRPathCollection(collection), env)
    assert result == ["yourSubstringValue"]


# ----------------
# Matches
# ----------------


def test_matches__returns_empty_if_input_collection_is_empty():
    collection = FHIRPathCollection([])
    result = Matches("FHIR").evaluate(collection, env)
    assert result == []


def test_matches__returns_empty_if_parameter_is_empty():
    collection = FHIRPathCollection(["FHIR"])
    result = Matches(EmptyCollection()).evaluate(collection, env)
    assert result == []


def test_matches__returns_false_if_mismatch():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = Matches(r"^(?:your).*").evaluate(FHIRPathCollection(collection), env)
    assert result == [False]


def test_matches__returns_true_if_full_match():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = Matches(r"^(?:my).*").evaluate(FHIRPathCollection(collection), env)
    assert result == [True]


def test_matches__returns_true_if_partial_match():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = Matches(r"Substring").evaluate(FHIRPathCollection(collection), env)
    assert result == [True]


def test_matches__returns_true_if_match_with_fhirpath():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = Matches(EnvironmentVariable("%regex")).evaluate(
        FHIRPathCollection(collection),
        FHIRPathEnvironment.from_environmental(regex=r"^(?:my).*"),
    )
    assert result == [True]


def test_matches__uses_dotall_mode():
    collection = FHIRPathCollection(["A\n\t\t\tB"])
    result = Matches(r"A.*B", "i").evaluate(collection, env)
    assert result == [True]


def test_matches__flag_case_insensitive():
    collection = FHIRPathCollection([FHIRPathCollectionItem(value="abc")])
    result = Matches("abc", "i").evaluate(collection, env)
    assert result == [True]


def test_matches__flag_multiline():
    collection = FHIRPathCollection([FHIRPathCollectionItem(value="""abc""")])
    result = Matches("abc", "m").evaluate(collection, env)
    assert result == [True]


def test_matches__flag_multiline_and_case_insensitive():
    collection = FHIRPathCollection([FHIRPathCollectionItem(value="abc")])
    result = Matches("abc", "im").evaluate(collection, env)
    assert result == [True]


def test_matches__string_representation():
    expression = Matches(r"^(?:my).*")
    assert str(expression) == "matches('^(?:my).*')"


def test_matches__returns_true_if_match_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = Matches(r"^(?:my).*").evaluate(FHIRPathCollection(collection), env)
    assert result == [True]


def test_matches__returns_false_if_not_match_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = Matches(r"^(?:your).*").evaluate(FHIRPathCollection(collection), env)
    assert result == [False]


# ----------------
# MatchesFull
# ----------------


def test_matchesfull__returns_empty_if_empty():
    collection = FHIRPathCollection()
    result = MatchesFull("").evaluate(collection, env)
    assert result == []


def test_matchesfull__returns_true_if_full_match():
    collection = FHIRPathCollection(["mySubstringValue"])
    result = MatchesFull(r"^(?:my).*").evaluate(collection, env)
    assert result == [True]


def test_matchesfull__returns_false_if_mismatch():
    collection = FHIRPathCollection(["mySubstringValue"])
    result = MatchesFull(r"^(?:your).*").evaluate(collection, env)
    assert result == [False]


def test_matchesfull__returns_false_if_partial_match():
    collection = FHIRPathCollection(["mySubstringValue"])
    result = MatchesFull(r"Substring").evaluate(collection, env)
    assert result == [False]


def test_matchesfull__uses_dotall_mode():
    collection = FHIRPathCollection(["A\n\t\t\tB"])
    result = Matches(r"A.*B", "i").evaluate(collection, env)
    assert result == [True]


def test_matchesfull__returns_true_if_match_with_fhirpath():
    collection = FHIRPathCollection(["mySubstringValue"])
    result = MatchesFull(EnvironmentVariable("%regex")).evaluate(
        collection,
        FHIRPathEnvironment.from_environmental(regex=r"^(?:my).*"),
    )
    assert result == [True]


def test_matchesfull__flag_case_insensitive():
    collection = FHIRPathCollection([FHIRPathCollectionItem(value="abc")])
    result = MatchesFull("abc", "i").evaluate(collection, env)
    assert result == [True]


def test_matchesfull__flag_multiline():
    collection = FHIRPathCollection([FHIRPathCollectionItem(value="abc")])
    result = MatchesFull("abc", "m").evaluate(collection, env)
    assert result == [True]


def test_matchesfull__flag_multiline_and_case_insensitive():
    collection = FHIRPathCollection([FHIRPathCollectionItem(value="abc")])
    result = MatchesFull("abc", "im").evaluate(collection, env)
    assert result == [True]


def test_matchesfull__string_representation():
    expression = MatchesFull(r"^(?:my).*", "m")
    assert str(expression) == "matchesFull('^(?:my).*', 'm')"


def test_matchesfull__returns_true_if_match_with_fhir_string_primitive():
    collection = FHIRPathCollection(
        [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    )
    result = MatchesFull(r"^(?:my).*").evaluate(collection, env)
    assert result == [True]


def test_matchesfull__returns_false_if_not_match_with_fhir_string_primitive():
    collection = FHIRPathCollection(
        [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    )
    result = MatchesFull(r"^(?:your).*").evaluate(collection, env)
    assert result == [False]


# ----------------
# ReplaceMatches
# ----------------


def test_replacematches__returns_empty_if_empty():
    collection = []
    result = ReplaceMatches("", "").evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_replacematches__pattern():
    collection = FHIRPathCollection([FHIRPathCollectionItem(value="mySubstringValue")])
    result = ReplaceMatches(r"^(?:my)", "your").evaluate(collection, env)
    assert result == ["yourSubstringValue"]


def test_replacematches__pattern_with_fhirpath():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = ReplaceMatches(
        EnvironmentVariable("%pattern"), EnvironmentVariable("%replacement")
    ).evaluate(
        FHIRPathCollection(collection),
        FHIRPathEnvironment.from_environmental(pattern=r"^(?:my)", replacement="your"),
    )
    assert result == ["yourSubstringValue"]


def test_replacematches__pattern_as_empty_string():
    collection = FHIRPathCollection([FHIRPathCollectionItem(value="abc")])
    result = ReplaceMatches("", "x").evaluate(collection, env)
    assert result == ["abc"]


def test_replacematches__flag_case_insensitive():
    collection = FHIRPathCollection([FHIRPathCollectionItem(value="abc")])
    result = ReplaceMatches("abc", "ABC", "i").evaluate(collection, env)
    assert result == ["ABC"]


def test_replacematches__flag_multiline():
    collection = FHIRPathCollection([FHIRPathCollectionItem(value="abc")])
    result = ReplaceMatches("abc", "ABC", "m").evaluate(collection, env)
    assert result == ["ABC"]


def test_replacematches__flag_multiline_and_case_insensitive():
    collection = FHIRPathCollection([FHIRPathCollectionItem(value="abc")])
    result = ReplaceMatches("abc", "ABC", "im").evaluate(collection, env)
    assert result == ["ABC"]


def test_replacematches__does_not_define_this():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    with patch(
        "fhircraft.fhir.path.engine.strings.Literal.evaluate",
        wraps=Literal("mySub").evaluate,
    ) as mock_evaluate:
        ReplaceMatches("mySub", "yourSub").evaluate(FHIRPathCollection(collection), env)
        mock_evaluate.assert_called()
        used_environment = mock_evaluate.call_args[0][1]
        assert isinstance(used_environment, FHIRPathEnvironment)
        assert "$this" not in used_environment


def test_replacematches__string_representation():
    expression = ReplaceMatches(r"^(?:my)", "your")
    assert str(expression) == "replaceMatches('^(?:my)', 'your')"


def test_replacematches__pattern_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = ReplaceMatches(r"^(?:my)", "your").evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == ["yourSubstringValue"]


# ----------------
# Length
# ----------------


def test_length_returns_empty_if_empty():
    collection = []
    result = Length().evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_length_returns_correct_length():
    collection = [FHIRPathCollectionItem(value="mySubstringValue")]
    result = Length().evaluate(FHIRPathCollection(collection), env)
    assert result == [16]


def test_length_string_representation():
    expression = Length()
    assert str(expression) == "length()"


def test_length_returns_correct_length_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="mySubstringValue"))]
    result = Length().evaluate(FHIRPathCollection(collection), env)
    assert result == [16]


# ----------------
# ToChars
# ----------------


def test_tochars_returns_empty_if_empty():
    collection = []
    result = ToChars().evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_tochars_returns_collection_of_characters():
    collection = [FHIRPathCollectionItem(value="ABC")]
    result = ToChars().evaluate(FHIRPathCollection(collection), env)
    assert list(result) == ["A", "B", "C"]


def test_tochars_string_representation():
    expression = ToChars()
    assert str(expression) == "toChars()"


def test_tochars_returns_collection_of_characters_with_fhir_string_primitive():
    collection = [FHIRPathCollectionItem(value=FHIRString(value="ABC"))]
    result = ToChars().evaluate(FHIRPathCollection(collection), env)
    assert list(result) == ["A", "B", "C"]


# ----------------
# Concatenation
# ----------------


def test_concatenation_returns_empty_string_if_empty():
    collection = []
    result = Concatenation(FHIRPathCollection([]), FHIRPathCollection([])).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == [""]


def test_concatenation_returns_concatenated_string():
    collection = []
    result = Concatenation(
        FHIRPathCollection([FHIRPathCollectionItem(value="Abc")]),
        FHIRPathCollection([FHIRPathCollectionItem(value="Bcd")]),
    ).evaluate(FHIRPathCollection(collection), env)
    assert result == ["AbcBcd"]


def test_concatenation_treats_empty_as_empty_string():
    collection = []
    result = Concatenation(
        FHIRPathCollection([FHIRPathCollectionItem(value="Abc")]),
        FHIRPathCollection([]),
    ).evaluate(FHIRPathCollection(collection), env)
    assert result == ["Abc"]


def test_concatenation_string_representation():
    expression = Concatenation(Literal("Abc"), Literal("Bcd"))
    assert str(expression) == "'Abc' & 'Bcd'"


def test_concatenation_returns_concatenated_string_with_fhir_string_primitives():
    collection = []
    result = Concatenation(
        FHIRPathCollection([FHIRPathCollectionItem(value=FHIRString(value="Abc"))]),
        FHIRPathCollection([FHIRPathCollectionItem(value=FHIRString(value="Bcd"))]),
    ).evaluate(FHIRPathCollection(collection), env)
    assert result == ["AbcBcd"]


# -------------
# Encode
# -------------


def test_encode__returns_empty_if_empty():
    collection = FHIRPathCollection()
    result = Encode(Literal("hex")).evaluate(collection, env)
    assert result == []


def test_encode__returns_empty_if_parameter_is_empty():
    collection = FHIRPathCollection.wrap("mySubstring")
    result = Encode(EmptyCollection()).evaluate(collection, env)
    assert result == []


@pytest.mark.parametrize(
    "format, string, expected",
    [
        ("hex", "test", "74657374"),
        ("base64", "test", "dGVzdA=="),
        ("urlbase64", "test", "dGVzdA=="),
        ("ascii", "test", "test"),
    ],
)
def test_encode__returns_correct_encoding(format, string, expected):
    collection = FHIRPathCollection.wrap(string)
    result = Encode(format).evaluate(collection, env)
    assert result == [expected]


def test_encode__raises_error_for_unsupported_format():
    collection = FHIRPathCollection.wrap("mySubstring")
    with pytest.raises(FHIRPathEvaluationError):
        Encode("unsupported_format").evaluate(collection, env)


def test_encode__string_representation():
    expression = Encode("hex")
    assert str(expression) == "encode('hex')"


# -------------
# Decode
# -------------


def test_decode__returns_empty_if_empty():
    collection = FHIRPathCollection()
    result = Decode(Literal("hex")).evaluate(collection, env)
    assert result == []


def test_decode__returns_empty_if_parameter_is_empty():
    collection = FHIRPathCollection.wrap("mySubstring")
    result = Decode(EmptyCollection()).evaluate(collection, env)
    assert result == []


@pytest.mark.parametrize(
    "format, string, expected",
    [
        ("hex", "74657374", "test"),
        ("base64", "dGVzdA==", "test"),
        ("urlbase64", "dGVzdA==", "test"),
        ("ascii", "test", "test"),
    ],
)
def test_decode__returns_correct_decoding(format, string, expected):
    collection = FHIRPathCollection.wrap(string)
    result = Decode(format).evaluate(collection, env)
    assert result == [expected]


def test_decode__raises_error_for_unsupported_format():
    collection = FHIRPathCollection.wrap("mySubstring")
    with pytest.raises(FHIRPathEvaluationError):
        Decode("unsupported_format").evaluate(collection, env)


def test_decode__string_representation():
    expression = Decode("hex")
    assert str(expression) == "decode('hex')"


# -------------
# Escape
# -------------


def test_escape__returns_empty_if_empty():
    collection = FHIRPathCollection()
    result = Escape(Literal("html")).evaluate(collection, env)
    assert result == []


def test_escape__returns_empty_if_parameter_is_empty():
    collection = FHIRPathCollection.wrap("mySubstring")
    result = Escape(EmptyCollection()).evaluate(collection, env)
    assert result == []


@pytest.mark.parametrize(
    "format, string, expected",
    [
        ("html", "<div>", "&lt;div&gt;"),
        ("json", '{"key": "1<2"}', '{\\"key\\": \\"1<2\\"}'),
    ],
)
def test_escape__returns_correct_escaped_string(format, string, expected):
    collection = FHIRPathCollection.wrap(string)
    result = Escape(format).evaluate(collection, env)
    assert result == [expected]


def test_escape__raises_error_for_unsupported_format():
    collection = FHIRPathCollection.wrap("mySubstring")
    with pytest.raises(FHIRPathEvaluationError):
        Escape("unsupported_format").evaluate(collection, env)


def test_escape__string_representation():
    expression = Escape("html")
    assert str(expression) == "escape('html')"


# -------------
# Unescape
# -------------


def test_unescape__returns_empty_if_empty():
    collection = FHIRPathCollection()
    result = Unescape(Literal("html")).evaluate(collection, env)
    assert result == []


def test_unescape__returns_empty_if_parameter_is_empty():
    collection = FHIRPathCollection.wrap("mySubstring")
    result = Unescape(EmptyCollection()).evaluate(collection, env)
    assert result == []


@pytest.mark.parametrize(
    "format, string, expected",
    [
        ("html", "&lt;div&gt;", "<div>"),
        ("json", '\\\\"1<2\\\\"', '"1<2"'),
        ("json", r"\u0041B", "AB"),
    ],
)
def test_unescape__returns_correct_unescaped_string(format, string, expected):
    collection = FHIRPathCollection.wrap(string)
    result = Unescape(format).evaluate(collection, env)
    assert result == [expected]


def test_unescape__raises_error_for_unsupported_format():
    collection = FHIRPathCollection.wrap("mySubstring")
    with pytest.raises(FHIRPathEvaluationError):
        Unescape("unsupported_format").evaluate(collection, env)


def test_unescape__string_representation():
    expression = Unescape("html")
    assert str(expression) == "unescape('html')"


# -------------
# Split
# -------------


def test_split__returns_empty_if_empty():
    collection = FHIRPathCollection()
    result = Split(Literal(",")).evaluate(collection, env)
    assert result == []


def test_split__returns_empty_if_parameter_is_empty():
    collection = FHIRPathCollection.wrap("mySubstring")
    result = Split(EmptyCollection()).evaluate(collection, env)
    assert result == []


@pytest.mark.parametrize(
    "separator, string, expected",
    [
        (",", "A,B,C", ["A", "B", "C"]),
        (",", "ABC", ["ABC"]),
        (",", "A,,C", ["A", "", "C"]),
        ("-", "2024-06-15", ["2024", "06", "15"]),
        (" ", "hello world", ["hello", "world"]),
    ],
)
def test_split__returns_correct_split(separator, string, expected):
    collection = FHIRPathCollection.wrap(string)
    result = Split(Literal(separator)).evaluate(collection, env)
    assert result == expected


def test_split__string_representation():
    expression = Split(Literal(","))
    assert str(expression) == "split(',')"


# -------------
# Join
# -------------


def test_join__returns_empty_if_empty():
    collection = FHIRPathCollection()
    result = Join(Literal(",")).evaluate(collection, env)
    assert result == []


def test_join__returns_empty_if_parameter_is_empty():
    collection = FHIRPathCollection.wrap("mySubstring")
    result = Join(EmptyCollection()).evaluate(collection, env)
    assert result == []


def test_join__defaults_to_empty_separator():
    collection = FHIRPathCollection.wrap(["A", "B", "C"])
    result = Join().evaluate(collection, env)
    assert result == ["ABC"]


@pytest.mark.parametrize(
    "separator, string, expected",
    [
        (",", ["A", "B", "C"], "A,B,C"),
        (",", ["ABC"], "ABC"),
        (",", ["A", "", "C"], "A,,C"),
        ("-", ["2024", "06", "15"], "2024-06-15"),
        (" ", ["hello", "world"], "hello world"),
    ],
)
def test_join__returns_correct_join(separator, string, expected):
    collection = FHIRPathCollection.wrap(string)
    result = Join(Literal(separator)).evaluate(collection, env)
    assert result == [expected]


def test_join__string_representation():
    expression = Join(Literal(","))
    assert str(expression) == "join(',')"


# -------------
# Trim
# -------------


def test_trim__returns_empty_if_empty():
    collection = FHIRPathCollection()
    result = Trim().evaluate(collection, env)
    assert result == []


@pytest.mark.parametrize(
    "string, expected",
    [
        ("  mySubstring  ", "mySubstring"),
        ("\tmySubstring\t", "mySubstring"),
        ("\nmySubstring\n", "mySubstring"),
        ("\rmySubstring\n", "mySubstring"),
        ("\n mySubstring\t\r", "mySubstring"),
    ],
)
def test_trim__returns_correct_trimmed_string(string, expected):
    collection = FHIRPathCollection.wrap(string)
    result = Trim().evaluate(collection, env)
    assert result == [expected]


def test_trim__string_representation():
    expression = Trim()
    assert str(expression) == "trim()"
