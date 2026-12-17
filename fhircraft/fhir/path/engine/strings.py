"""
The functions in this section operate on collections with a single item. If there is more than one item, or an item that is not a String, the evaluation of the expression will end and signal an error to the calling environment.

To use these functions over a collection with multiple items, one may use filters like `where()` and `select()`:

    Patient.name.given.select(substring(0))
"""

import re
import html
import json

from fhircraft.fhir.path.engine.core import (
    FHIRPathNode,
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathFunction,
    Literal,
)
from fhircraft.exceptions import FHIRPathEvaluationError, FHIRPathException
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.path.utils import (
    _evaluate_and_prepare_collection_values,
)
import fhircraft.fhir.path.engine.literals as System

__all__ = [
    "IndexOf",
    "Substring",
    "StartsWith",
    "EndsWith",
    "Contains",
    "Upper",
    "Lower",
    "Replace",
    "Matches",
    "MatchesFull",
    "ReplaceMatches",
    "ToChars",
    "Length",
    "Concatenation",
    "Decode",
    "Encode",
    "Escape",
    "Unescape",
    "Split",
    "Join",
    "Trim",
]


class StringManipulationFunction(FHIRPathFunction):
    """
    Abstract class definition for category of string manipulation FHIRPath functions.
    """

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
        return collection[0]

    def _process_regex_flags(
        self,
        flags: Literal | FHIRPathNode | None,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> int:
        """
        Processes regex flags for string manipulation functions.

        Args:
            flags (Literal | FHIRPathNode | None): The regex flags as a string or FHIRPath node that resolves to a string. If `None`, no flags are applied.
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The FHIRPath evaluation environment.

        Returns:
            int: The combined regex flags.

        Raises:
            FHIRPathException: If an unsupported flag is provided.
        """
        from fhircraft.fhir.resources.base.primitives import StringBase
        import re

        if flags:
            flags = self._evaluate_argument(flags, collection, environment).single()
            flags = self.validate_parameter(flags, (System.String,)).to_python()
            if flags == "m":
                return re.MULTILINE
            elif flags == "i":
                return re.IGNORECASE
            elif flags == "im":
                return re.MULTILINE | re.IGNORECASE
        return 0


class IndexOf(StringManipulationFunction):
    """
    A representation of the FHIRPath [`indexOf()`](https://hl7.org/fhirpath/N1/#indexofsubstring-string-integer) function.

    Attributes:
        substring (str | FHIRPathNode): Subtring query or FHIRPath that resolves to a string..
    """

    def __init__(self, substring: str | FHIRPathNode):
        if isinstance(substring, str):
            substring = Literal(substring)
        if not isinstance(substring, FHIRPathNode):
            raise FHIRPathException(
                "IndexOf() argument must be a literal string or a valid FHIRPath."
            )
        self.substring = substring

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the 0-based index of the first position substring is found in the input string,
        or `-1` if it is not found.
        If substring is an empty string (`''`), the function returns `0`.
        If the input or substring is empty (`[]`), the result is empty (`[]`).

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If input collection has more than one item.
            FHIRPathException: If the item in the input collection is not a string.

        """
        if not collection:
            return FHIRPathCollection()

        # Get string value
        string_item = self._validate_as_singleton(collection)
        # Evaluate parameters
        substring = self._evaluate_argument(
            self.substring, collection, environment
        ).single()
        # Validate all components
        string_item = self.validate_parameter(string_item, (System.String,))
        substring = self.validate_parameter(substring, (System.String,))
        # Do not allow empty substring
        if substring is None:
            raise FHIRPathException(
                "IndexOf() argument must resolve in a non-empty string."
            )
        return FHIRPathCollection.wrap(collection[0].find(substring))


class Substring(StringManipulationFunction):
    """
    A representation of the FHIRPath [`substring()`](https://hl7.org/fhirpath/N1/#substringstart-integer-length-integer-string) function.

    Attributes:
        start (int | FHIRPathNode): Start index of the substring  or FHIRPath that resolves to an integer.
        length (Optional[int | FHIRPathNode]): Optional, length of the substring  or FHIRPath that resolves to an integer.
    """

    def __init__(
        self, start: int | FHIRPathNode, length: int | FHIRPathNode | None = None
    ):
        self.start: FHIRPathNode = Literal(start) if isinstance(start, int) else start
        self.length: FHIRPathNode | None = (
            Literal(length) if isinstance(length, int) else length
        )

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the part of the string starting at position start (zero-based). If length is given, will
        return at most length number of characters from the input string.
        If start lies outside the length of the string, the function returns empty (`[]`). If there are
        less remaining characters in the string than indicated by length, the function returns just the
        remaining characters.
        If the input or start is empty, the result is empty.
        If an empty length is provided, the behavior is the same as if length had not been provided.


        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If input collection has more than one item.
            FHIRPathException: If the item in the input collection is not a string.

        """
        # Return empty collection if input collection is empty
        if not collection:
            return FHIRPathCollection()
        # Get string value
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Evaluate parameters
        start = self._evaluate_argument(self.start, collection, environment).single()
        if start is None:
            # If start evaluates to empty, return empty collection
            return FHIRPathCollection()
        start = self.validate_parameter(start, (System.Integer,)).to_python()
        if self.length:
            length = self._evaluate_argument(
                self.length, collection, environment
            ).single()
            if length is not None:
                length = self.validate_parameter(length, (System.Integer,)).to_python()
        else:
            length = None
        # If start is outside the valid range of the string, return empty collection
        if start < 0 or start > len(string) - 1:
            return FHIRPathCollection()
        # Apply substring extraction
        if length is None or length == []:
            return FHIRPathCollection.wrap(string[start:])
        if length <= 0:
            return FHIRPathCollection.wrap("")
        return FHIRPathCollection.wrap(string[start : start + length])


class StartsWith(StringManipulationFunction):
    """
    A representation of the FHIRPath [`startsWith()`](https://hl7.org/fhirpath/N1/#startswithprefix-string-boolean) function.

    Attributes:
        prefix (str | FHIRPathNode): String prefix to query or FHIRPath that resolves to a string..
    """

    def __init__(self, prefix: str | FHIRPathNode):
        if isinstance(prefix, str):
            prefix = Literal(prefix)
        if not isinstance(prefix, FHIRPathNode):
            raise FHIRPathException(
                "StartsWith() argument must be a string literal or a valid FHIRPath."
            )
        self.prefix = prefix

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns true when the input string starts with the given prefix.
        If prefix is the empty string (`''`), the result is `True`.
        If the input collection is empty, the result is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If input collection has more than one item.
            FHIRPathException: If the item in the input collection is not a string.

        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Get prefix value
        prefix = self._evaluate_argument(self.prefix, collection, environment).single()
        prefix = self.validate_parameter(prefix, (System.String,)).to_python()
        # If prefix is empty string, return True
        if not prefix:
            return FHIRPathCollection.wrap(True)
        # Check for prefix presence
        return FHIRPathCollection.wrap(string.startswith(prefix))


class EndsWith(StringManipulationFunction):
    """
    A representation of the FHIRPath [`endsWith()`](https://hl7.org/fhirpath/N1/#endswithsuffix-string-boolean) function.

    Attributes:
        suffix (str | FHIRPathNode): String suffix to query  or FHIRPath that resolves to a string.
    """

    def __init__(self, suffix: str | FHIRPathNode):
        if isinstance(suffix, str):
            suffix = Literal(suffix)
        if not isinstance(suffix, FHIRPathNode):
            raise FHIRPathException(
                "EndsWith() argument must be a string literal or a valid FHIRPath."
            )
        self.suffix = suffix

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns true when the input string ends with the given suffix.
        If suffix is the empty string (`''`), the result is `True`.
        If the input collection is empty, the result is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If input collection has more than one item.
            FHIRPathException: If the item in the input collection is not a string.

        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Get suffix value
        suffix = self._evaluate_argument(self.suffix, collection, environment).single()
        suffix = self.validate_parameter(suffix, (System.String,)).to_python()
        if not suffix:
            return FHIRPathCollection.wrap(True)
        # Check for suffix presence
        return FHIRPathCollection.wrap(string.endswith(suffix))


class Contains(StringManipulationFunction):
    """
    A representation of the FHIRPath [`contains()`](https://hl7.org/fhirpath/N1/#containssubstring-string-boolean) function.

    Attributes:
        substring (str | FHIRPathNode): Substring to query or FHIRPath that resolves to a string.
    """

    def __init__(self, substring: str | FHIRPathNode):
        if isinstance(substring, str):
            substring = Literal(substring)
        if not isinstance(substring, FHIRPathNode):
            raise FHIRPathException(
                "Contains() argument must be a string literal or a valid FHIRPath."
            )
        self.substring = substring

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns true when the given substring is a substring of the input string.
        If substring is the empty string (`''`), the result is `True`.
        If the input collection is empty, the result is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If input collection has more than one item.
            FHIRPathException: If the item in the input collection is not a string.

        Note:
            Note: The FHIRPath `.contains()` function described here is a string function that looks
            for a substring in a string. This is different than the `contains` FHIRPath operator, which
            is a list operator that looks for an element in a list.

        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Get substring value
        substring = self._evaluate_argument(
            self.substring, collection, environment
        ).single()
        substring = self.validate_parameter(substring, (System.String,)).to_python()
        if not substring:
            return FHIRPathCollection.wrap(True)
        # Check for substring presence
        return FHIRPathCollection.wrap(substring in string)


class Upper(StringManipulationFunction):
    """
    A representation of the FHIRPath [`upper()`](https://hl7.org/fhirpath/N1/#upper-string) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the input string with all characters converted to upper case.
        If the input collection is empty, the result is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If input collection has more than one item.
            FHIRPathException: If the item in the input collection is not a string.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Apply upper case transformation
        return FHIRPathCollection.wrap(string.upper())


class Lower(StringManipulationFunction):
    """
    A representation of the FHIRPath [`lower()`](https://hl7.org/fhirpath/N1/#lower-string) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the input string with all characters converted to lower case.
        If the input collection is empty, the result is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If input collection has more than one item.
            FHIRPathException: If the item in the input collection is not a string.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Apply lower case transformation
        return FHIRPathCollection.wrap(string.lower())


class Replace(StringManipulationFunction):
    """
    A representation of the FHIRPath [`replace()`](https://hl7.org/fhirpath/N1/#replacepattern-string-substitution-string-string) function.

    Attributes:
        pattern (str | FHIRPathNode): Substring to substitute or FHIRPath that resolves to a string.
        substitution (str | FHIRPathNode): String to substitute `pattern` with or FHIRPath that resolves to a string.
    """

    def __init__(
        self,
        pattern: str | FHIRPathNode | FHIRPathCollection,
        substitution: str | FHIRPathNode | FHIRPathCollection,
    ):
        if isinstance(pattern, str):
            self.pattern = Literal(pattern)
        elif isinstance(pattern, list):
            if len(pattern) > 0 and isinstance(pattern[0], FHIRPathCollectionItem):
                self.pattern = (
                    Literal(pattern[0])
                    if not isinstance(pattern[0], Literal)
                    else pattern[0]
                )
            else:
                self.pattern = Literal(None)
        elif isinstance(pattern, FHIRPathNode):
            self.pattern = pattern
        else:
            raise FHIRPathException(
                "Replace() pattern argument must be a string literal or valid FHIRPath."
            )

        if isinstance(substitution, str):
            self.substitution = Literal(substitution)
        elif isinstance(substitution, list):
            if len(substitution) > 0 and isinstance(
                substitution[0], FHIRPathCollectionItem
            ):
                self.substitution = (
                    Literal(substitution[0])
                    if not isinstance(substitution[0], Literal)
                    else substitution[0]
                )
            else:
                self.substitution = Literal(None)
        elif isinstance(substitution, FHIRPathNode):
            self.substitution = substitution
        else:
            raise FHIRPathException(
                "Replace() substitution argument must be a string literal or valid FHIRPath."
            )

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the input string with all instances of `pattern` replaced with `substitution`.
        If the substitution is the empty string (`''`), instances of pattern are removed from the result.
        If pattern is the empty string (`''`), every character in the input string is surrounded by
        the substitution, e.g. `'abc'.replace('','x')` becomes `'xaxbxcx'`.
        If the input collection, pattern, or substitution are empty, the result is empty ({ }).

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If input collection has more than one item.
            FHIRPathException: If the item in the input collection is not a string.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Evaluate parameters
        substitution = self._evaluate_argument(
            self.substitution, collection, environment
        ).single()
        pattern = self._evaluate_argument(
            self.pattern, collection, environment
        ).single()
        # If either the substitution or pattern is empty, return an empty collection
        if len(substitution) is None or len(pattern) is None:
            return FHIRPathCollection()
        # Validate parameters
        substitution = self.validate_parameter(
            substitution, (System.String,)
        ).to_python()
        pattern = self.validate_parameter(pattern, (System.String,)).to_python()
        # Apply replacement
        return FHIRPathCollection(
            [FHIRPathCollectionItem.wrap(string.replace(pattern, substitution))]
        )


class Matches(StringManipulationFunction):
    """
    A representation of the FHIRPath [`matches()`](https://hl7.org/fhirpath/N1/#matchesregex-string-boolean) function.

    Attributes:
        regex (str | FHIRPathNode): Regular expression to match or FHIRPath that resolves to a string.
    """

    def __init__(
        self, regex: str | FHIRPathNode, flag: str | FHIRPathNode | None = None
    ):
        if isinstance(regex, str):
            regex = Literal(regex)
        if not isinstance(regex, FHIRPathNode):
            raise FHIRPathException(
                "Matches() argument must be a string literal or valid FHIRPath."
            )
        self.regex = regex
        if isinstance(flag, str):
            flag = Literal(flag)
        if flag is not None and not isinstance(flag, FHIRPathNode):
            raise FHIRPathException(
                "Matches() flags argument must be a string literal or valid FHIRPath."
            )
        self.flag = flag

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns `True` when the value matches the given regular expression. Regular expressions
        should function consistently, regardless of any culture- and locale-specific settings
        in the environment, should be case-sensitive, use 'single line' mode and allow Unicode characters.
        If the input collection or regex are empty, the result is empty (`[]`).

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If input collection has more than one item.
            FHIRPathException: If the item in the input collection is not a string.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Get regex value
        regex = self._evaluate_argument(self.regex, collection, environment).single()
        # If the regex evaluates to empty collection, return an empty collection
        if regex is None:
            return FHIRPathCollection()
        regex = self.validate_parameter(regex, (System.String,)).to_python()
        # Process regex flags
        flags = self._process_regex_flags(self.flag, collection, environment)
        # Ensure DOTALL mode is always enabled
        flags = flags | re.DOTALL
        # Apply regex match
        return FHIRPathCollection.wrap(bool(re.search(regex, string, flags)))


class MatchesFull(StringManipulationFunction):
    """
    A representation of the FHIRPath [`fullMatches()`](https://hl7.org/fhirpath/STU3/en/#matchesfullregex--string-flags--string--boolean) function.

    Attributes:
        regex (str | FHIRPathNode): Regular expression to match or FHIRPath that resolves to a string.
    """

    def __init__(
        self, regex: str | FHIRPathNode, flag: str | FHIRPathNode | None = None
    ):
        if isinstance(regex, str):
            regex = Literal(regex)
        if not isinstance(regex, FHIRPathNode):
            raise FHIRPathException(
                "MatchesFull() argument must be a string literal or valid FHIRPath."
            )
        self.regex = regex
        if isinstance(flag, str):
            flag = Literal(flag)
        if flag is not None and not isinstance(flag, FHIRPathNode):
            raise FHIRPathException(
                "MatchesFull() flags argument must be a string literal or valid FHIRPath."
            )
        self.flag = flag

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns `True` when the value completely matches the given regular expression. Regular expressions
        should function consistently, regardless of any culture- and locale-specific settings
        in the environment, should be case-sensitive, use 'single line' mode and allow Unicode characters.
        If the input collection or regex are empty, the result is empty (`[]`).

        This differs from `matches()` in that it requires the entire string to match the regex, not just a substring.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If input collection has more than one item.
            FHIRPathException: If the item in the input collection is not a string.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Get regex value
        regex = self._evaluate_argument(self.regex, collection, environment).single()
        # If the regex evaluates to an empty collection, return an empty collection
        if regex is None:
            return FHIRPathCollection()
        regex = self.validate_parameter(regex, (System.String,)).to_python()
        # Process regex flags
        flags = self._process_regex_flags(self.flag, collection, environment)
        # Ensure DOTALL mode is always enabled
        flags = flags | re.DOTALL
        # Apply regex match
        return FHIRPathCollection.wrap(bool(re.match(regex, string, flags)))


class ReplaceMatches(StringManipulationFunction):
    """
    A representation of the FHIRPath [`replaceMatches()`](https://hl7.org/fhirpath/N1/#replacematchesregex-string-substitution-string-string) function.

    Attributes:
        regex (str | FHIRPathNode): Regular expression to substitute or FHIRPath that resolves to a string.
        substitution (str | FHIRPathNode): String to substitute `regex` with or FHIRPath that resolves to a string.
    """

    def __init__(
        self,
        regex: str | FHIRPathNode,
        substitution: str | FHIRPathNode,
        flag: str | FHIRPathNode | None = None,
    ):
        if isinstance(regex, str):
            regex = Literal(regex)
        if not isinstance(regex, FHIRPathNode):
            raise FHIRPathException(
                "ReplaceMatches() regex argument must be a string literal or valid FHIRPath."
            )
        if isinstance(substitution, str):
            substitution = Literal(substitution)
        if not isinstance(substitution, FHIRPathNode):
            raise FHIRPathException(
                "ReplaceMatches() substitution argument must be a string literal or valid FHIRPath."
            )
        if flag is not None:
            if isinstance(flag, str):
                flag = Literal(flag)
            if not isinstance(flag, FHIRPathNode):
                raise FHIRPathException(
                    "ReplaceMatches() flag argument must be a string literal or valid FHIRPath."
                )
        self.regex = regex
        self.substitution = substitution
        self.flag = flag

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Matches the input using the regular expression in regex and replaces each match with the
        substitution string. The substitution may refer to identified match groups in the regular expression.
        If the input collection, regex, or substitution are empty, the result is empty (`[]`).

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If input collection has more than one item.
            FHIRPathException: If the item in the input collection is not a string.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Evaluate regex pattern
        regex = self._evaluate_argument(self.regex, collection, environment).single()
        regex = self.validate_parameter(regex, (System.String,)).to_python()
        # Evaluate substitution parameters
        substitution = self._evaluate_argument(
            self.substitution, collection, environment
        ).single()
        substitution = self.validate_parameter(
            substitution, (System.String,)
        ).to_python()
        # If either the substitution or pattern is empty, return an empty collection
        if len(substitution) is None or len(regex) is None:
            return FHIRPathCollection()
        # Evaluate regex flags
        flags = self._process_regex_flags(self.flag, collection, environment)
        # If the regex pattern is empty, return the original string as a collection
        if regex == "":
            return FHIRPathCollection.wrap(string)
        return FHIRPathCollection.wrap(re.sub(regex, substitution, string, flags=flags))


class Length(StringManipulationFunction):
    """
    A representation of the FHIRPath [`length()`](https://hl7.org/fhirpath/N1/#length-integer) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the length of the input string. If the input collection is empty (`[]`), the result is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If input collection has more than one item.
            FHIRPathException: If the item in the input collection is not a string.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Return the length of the string as a collection
        return FHIRPathCollection([FHIRPathCollectionItem.wrap(len(string))])


class ToChars(StringManipulationFunction):
    """
    A representation of the FHIRPath [`toChars()`](https://hl7.org/fhirpath/N1/#length-integer) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the list of characters in the input string. If the input collection is empty (`[]`), the result is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If input collection has more than one item.
            FHIRPathException: If the item in the input collection is not a string.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Split into characters
        return FHIRPathCollection([character for character in string])


class Encode(StringManipulationFunction):
    """
    A representation of the FHIRPath [`encode()`](https://hl7.org/fhirpath/STU3/en/#encodeformat--string--string) function.

    Attributes:
        format (FHIRPathNode | FHIRPathCollection): The format to use for encoding.
    """

    def __init__(self, format: str | FHIRPathNode):
        if isinstance(format, str):
            format = Literal(format)
        self.format = format

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the encoded representation of the collection based on the specified format.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection): The output collection.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Evaluate the format argument
        format = self._evaluate_argument(self.format, collection, environment).single()
        # Return an empty collection if the format is not specified.
        if format is None:
            return FHIRPathCollection([])
        format = self.validate_parameter(format, (System.String,)).to_python()

        if format == "hex":
            return FHIRPathCollection.wrap(string.encode().hex())
        elif format == "base64":
            import base64

            return FHIRPathCollection.wrap(base64.b64encode(string.encode()).decode())
        elif format == "urlbase64":
            import base64
            import urllib.parse

            return FHIRPathCollection.wrap(
                base64.urlsafe_b64encode(string.encode()).decode()
            )
        elif format == "ascii":
            return FHIRPathCollection.wrap("".join([chr(ord(c)) for c in string]))
        else:
            raise FHIRPathEvaluationError(f"Unsupported format: {format}")


class Decode(StringManipulationFunction):
    """
    A representation of the FHIRPath [`decode()`](https://hl7.org/fhirpath/STU3/en/#decodeformat--string--string) function.

    Attributes:
        format (FHIRPathNode | FHIRPathCollection): The format to use for decoding.
    """

    def __init__(self, format: str | FHIRPathNode):
        if isinstance(format, str):
            format = Literal(format)
        self.format = format

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the decoded representation of the collection based on the specified format.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection): The output collection.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # If the content being decoded is not a valid UTF-8 value, the result will be empty.
        try:
            string.encode("utf-8")
        except UnicodeEncodeError:
            return FHIRPathCollection()
        # Evaluate the format argument
        format = self._evaluate_argument(self.format, collection, environment).single()
        # Return an empty collection if the format is not specified.
        if format is None:
            return FHIRPathCollection([])
        format = self.validate_parameter(format, (System.String,)).to_python()

        if format == "hex":
            return FHIRPathCollection.wrap(bytes.fromhex(string).decode())
        elif format == "base64":
            import base64

            return FHIRPathCollection.wrap(base64.b64decode(string.encode()).decode())
        elif format == "urlbase64":
            import base64
            import urllib.parse

            return FHIRPathCollection.wrap(
                base64.urlsafe_b64decode(string.encode()).decode()
            )
        elif format == "ascii":
            return FHIRPathCollection.wrap("".join([chr(ord(c)) for c in string]))
        else:
            raise FHIRPathEvaluationError(f"Unsupported format: {format}")


class Escape(StringManipulationFunction):
    """
    A representation of the FHIRPath [`escape()`](https://hl7.org/fhirpath/N1/#escape-string-string) function.

    Attributes:
        target (str | FHIRPathNode): Target system either `html` or `json`
    """

    def __init__(self, target: str | FHIRPathNode):
        if isinstance(target, str):
            target = Literal(target)
        if not isinstance(target, FHIRPathNode):
            raise FHIRPathException(
                "escape() `target` argument must be a string literal or a valid FHIRPath."
            )
        self.target = target

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the escaped string for the given target system.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathEvaluationError: If the target system is not supported.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Get target value
        target = self._evaluate_argument(self.target, collection, environment).single()
        # If the target is empty, return an empty collection
        if target is None:
            return FHIRPathCollection()
        target = self.validate_parameter(target, (System.String,)).to_python()

        # Escape string based on target system
        if target == "html":
            import html

            escaped_string = html.escape(string)
        elif target == "json":
            import json

            escaped_string = json.dumps(string)[1:-1]  # Remove surrounding quotes
        else:
            raise FHIRPathEvaluationError(
                f"Unsupported escape target: {target}. Supported targets are 'html' and 'json'."
            )

        return FHIRPathCollection.wrap(escaped_string)


class Unescape(StringManipulationFunction):
    """
    A representation of the FHIRPath [`unescape()`](https://hl7.org/fhirpath/N1/#unescape-string-string) function.

    Attributes:
        target (str | FHIRPathNode): Target system either `html` or `json`
    """

    def __init__(self, target: str | FHIRPathNode):
        if isinstance(target, str):
            target = Literal(target)
        if not isinstance(target, FHIRPathNode):
            raise FHIRPathException(
                "unescape() `target` argument must be a string literal or a valid FHIRPath."
            )
        self.target = target

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the unescaped string for the given target system.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathEvaluationError: If the target system is not supported.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Get target value
        target = self._evaluate_argument(self.target, collection, environment).single()
        # If the target is empty, return an empty collection
        if target is None:
            return FHIRPathCollection()
        target = self.validate_parameter(target, (System.String,)).to_python()

        # Unescape string based on target system
        if target == "html":
            unescaped_string = html.unescape(string)
        elif target == "json":
            unescaped_string = (
                string.encode()
                .decode("unicode_escape")
                .encode()
                .decode("unicode_escape")
            )
        else:
            raise FHIRPathEvaluationError(
                f"Unsupported unescape target: {target}. Supported targets are 'html' and 'json'."
            )

        return FHIRPathCollection.wrap(unescaped_string)


class Join(StringManipulationFunction):
    """
    A representation of the FHIRPath [`join()`](https://hl7.org/fhirpath/N1/#join-string-string) function.

    Attributes:
        separator (str | FHIRPathNode): The separator string used to join the collection items, defaults to an empty string.
    """

    def __init__(self, separator: str | FHIRPathNode = ""):
        if isinstance(separator, str):
            separator = Literal(separator)
        if not isinstance(separator, FHIRPathNode):
            raise FHIRPathException(
                "join() `separator` argument must be a string literal or a valid FHIRPath."
            )
        self.separator = separator

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the joined string for the given collection using the specified separator.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get separator value
        separator = self._evaluate_argument(
            self.separator, collection, environment
        ).single()
        # If the separator is empty, return an empty collection
        if separator is None:
            return FHIRPathCollection()
        separator = self.validate_parameter(separator, (System.String,)).to_python()
        # Join all items in the collection using the separator
        return FHIRPathCollection.wrap(
            separator.join(
                [
                    self.validate_parameter(item, (System.String,)).to_python()
                    for item in collection
                ]
            )
        )


class Split(StringManipulationFunction):
    """
    A representation of the FHIRPath [`split()`](https://hl7.org/fhirpath/N1/#split-string-string) function.

    Attributes:
        separator (str | FHIRPathNode): The separator string used to split the input string.
    """

    def __init__(self, separator: str | FHIRPathNode):
        if isinstance(separator, str):
            separator = Literal(separator)
        if not isinstance(separator, FHIRPathNode):
            raise FHIRPathException(
                "split() `separator` argument must be a string literal or a valid FHIRPath."
            )
        self.separator = separator

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the split strings for the given input string using the specified separator.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Get separator value
        separator = self._evaluate_argument(
            self.separator, collection, environment
        ).single()
        # If the separator is empty, return an empty collection
        if separator is None:
            return FHIRPathCollection()
        separator = self.validate_parameter(separator, (System.String,)).to_python()
        # Split the string using the separator and wrap the result in a FHIRPathCollection
        return FHIRPathCollection.wrap(string.split(separator))


class Trim(StringManipulationFunction):
    """
    A representation of the FHIRPath [`trim()`](https://hl7.org/fhirpath/N1/#trim-string) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the trimmed string for the given input string.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        # If the input collection is empty, return an empty collection
        if not collection:
            return FHIRPathCollection()
        # Get string
        string = self._validate_as_singleton(collection)
        string = self.validate_parameter(string, (System.String,)).to_python()
        # Trim the string and wrap the result in a FHIRPathCollection
        return FHIRPathCollection.wrap(string.strip())


class Concatenation(FHIRPathNode):
    """
    A representation of the FHIRPath [`&`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    def __init__(
        self,
        left: FHIRPathNode | FHIRPathCollection,
        right: FHIRPathNode | FHIRPathCollection,
    ):
        self.left = left
        self.right = right

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        For strings, will concatenate the strings, where an empty operand is taken to be the empty string.
        This differs from + on two strings, which will result in an empty collection when one of the operands
        is empty. This operator is specifically included to simplify treating an empty collection as an empty
        string, a common use case in string manipulation.


        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If either expression evaluates to a non-singleton collection.
        """
        left_value, right_value = _evaluate_and_prepare_collection_values(
            self,
            self.left,
            self.right,
            collection,
            environment,
            prevent_all_empty=False,
        )
        # Ensure left and right values are strings
        left_value = self.validate_parameter(
            left_value or "", (System.String,)
        ).to_python()
        right_value = self.validate_parameter(
            right_value or "", (System.String,)
        ).to_python()
        return FHIRPathCollection(
            [FHIRPathCollectionItem.wrap(f"{left_value}{right_value}")]
        )

    def __str__(self):
        return f"{self.left} & {self.right}"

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
