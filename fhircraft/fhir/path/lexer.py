import json
import re
from decimal import Decimal

import ply.lex

from fhircraft import SUPPORTED_FHIR_RELEASES
from fhircraft.exceptions import FHIRPathLexingError
from fhircraft.fhir.path.utils import _underline_error_in_fhir_path
from fhircraft.fhir.resources.datatypes.registry import get_registry


class MergeLexerMetaclass(type):
    def __new__(metacls, name, bases, attrs):
        base_literals = []
        base_reserved_words = {}
        base_tokens = []
        for base in bases:
            try:
                base_literals.extend(base.literals)
                base_reserved_words.update(base.reserved_words)
                base_tokens.extend(base.tokens)
            except AttributeError:
                continue

        try:
            literals = attrs["literals"]
            reserved_words = attrs["reserved_words"]
            tokens = attrs["tokens"]
        except KeyError:
            pass
        else:
            attrs["literals"] = list(set(literals + base_literals))
            attrs["reserved_words"] = base_reserved_words | reserved_words
            attrs["tokens"] = list(set(base_tokens + tokens))
            attrs["root_nodes"] = {
                resource
                for resource in set(
                    [
                        resource
                        for release in SUPPORTED_FHIR_RELEASES
                        for resource in get_registry(release).all_names(kind="resource")
                    ]
                )
            }

        return super().__new__(metacls, name, bases, attrs)


class FHIRPathLexer(metaclass=MergeLexerMetaclass):
    """
    A Lexical analyzer for JsonPath.

    """

    def __init__(self, debug=False):
        self.debug = debug
        if self.__doc__ is None:
            raise FHIRPathLexingError("Docstrings have been removed by design of PLY.")

        # Create the lexer once during initialization for better performance
        self.lexer = ply.lex.lex(module=self)

    def tokenize(self, string):
        """
        Maps a string to an iterator over tokens. In other words: [char] -> [token]
        """

        # Reuse the existing lexer instead of creating a new one each time
        self.lexer.latest_newline = 0
        self.lexer.string_value = None
        self.lexer.input(string)

        while True:
            t = self.lexer.token()
            if t is None:
                break
            t.col = t.lexpos - self.lexer.latest_newline
            yield t

        if self.lexer.string_value is not None:
            raise FHIRPathLexingError("Unexpected EOF in string literal or identifier")

    #: The single-character escapes of FHIRPath strings (`ESC` in the grammar).
    _STRING_ESCAPES = {
        "'": "'",
        '"': '"',
        "`": "`",
        "\\": "\\",
        "/": "/",
        "f": "\f",
        "n": "\n",
        "r": "\r",
        "t": "\t",
    }

    #: An escape sequence: a surrogate pair, a Unicode escape or any other `\\` escape.
    _ESCAPE_PATTERN = re.compile(
        r"\\(?:u[dD][89aAbB][0-9a-fA-F]{2}\\u[dD][c-fC-F][0-9a-fA-F]{2}|u[0-9a-fA-F]{4}|.)"
    )

    def _decode_escapes(self, value, escapes):
        """Decode the Unicode escapes of *value* and the single-character *escapes*.

        Other backslash sequences are not FHIRPath escapes and are kept as written,
        so that regular expressions such as `'\\d+'` keep their meaning. A `\\u`
        that is not followed by four hexadecimal digits is a syntax error.
        """

        def decode(match):
            escape = match.group()
            if escape == r"\u":
                raise FHIRPathLexingError(
                    f"FHIRPath lexer error - Invalid Unicode escape in {value!r}: "
                    "\\u must be followed by four hexadecimal digits."
                )
            if escape.startswith(r"\u"):
                return json.loads(f'"{escape}"')
            return escapes.get(escape[1], escape)

        return self._ESCAPE_PATTERN.sub(decode, value)

    def _decode_string_escapes(self, value):
        """Decode the escapes of a string literal's content (`\\'`, `\\n`, `\\u002a`, ...)."""
        return self._decode_escapes(value, self._STRING_ESCAPES)

    def _decode_identifier_unicode(self, value):
        return self._decode_escapes(value, {})

    # ============== PLY Lexer specification ==================
    #
    # Tokenizer for FHIRpath
    #
    # =========================================================

    # Symbols (http://hl7.org/fhirpath/N1/#symbols)
    # -------------------------------------------------------------------------------
    # Symbols provide structure to the language and allow symbolic invocation of common
    # operators such as addition. FHIRPath defines the following symbols:
    literals = [
        ".",
        ",",
        "[",
        "]",
        "(",
        ")",
        "{",
        "}",
        "+",
        "-",
        "*",
        "|",
        "/",
        "&",
    ]

    reserved_words = {
        # operators (http://hl7.org/fhirpath/N1/#operator-precedence)
        # -------------------------------------------------------------------------------
        **{
            "div": "DIV",
            "mod": "MOD",
            "is": "IS",
            "as": "AS",
            "in": "IN",
            "contains": "CONTAINS",
            "and": "AND",
            "xor": "XOR",
            "or": "OR",
            "implies": "IMPLIES",
            "ofType": "OFTYPE",
        },
        # Boolean (http://hl7.org/fhirpath/N1/#boolean)
        # -------------------------------------------------------------------------------
        **{operator: "BOOLEAN" for operator in ["true", "false"]},
        # Calendar Duration (http://hl7.org/fhirpath/N1/#boolean)
        # -------------------------------------------------------------------------------
        # For time-valued quantities, in addition to the definite duration UCUM units,
        # FHIRPath defines calendar duration keywords for calendar duration units
        **{
            operator: "CALENDAR_DURATION"
            for operator in [
                "week",
                "weeks",
                "month",
                "months",
                "year",
                "years",
                "day",
                "days",
                "hour",
                "hours",
                "minute",
                "minutes",
                "second",
                "seconds",
                "millisecond",
                "milliseconds",
            ]
        },
    }

    # List of token names
    tokens = list(set(reserved_words.values())) + [
        "ROOT_NODE",
        "IDENTIFIER",
        "INTEGER",
        "LONG",
        "DECIMAL",
        "DATE",
        "TIME",
        "DATETIME",
        "CHOICE_ELEMENT",
        "STRING",
        "CONTEXTUAL_OPERATOR",
        "ENVIRONMENTAL_VARIABLE",
        "GREATER_THAN",
        "GREATER_EQUAL_THAN",
        "LESS_THAN",
        "LESS_EQUAL_THAN",
        "EQUAL",
        "NOT_EQUAL",
        "EQUIVALENT",
        "NOT_EQUIVALENT",
    ]

    def t_ignore_WHITESPACE(self, t):
        # Whitespace (http://hl7.org/fhirpath/N1/#whitespace)
        # -------------------------------------------------------------------------------
        # FHIRPath defines tab (\t), space ( ), line feed (\n) and carriage return (\r) as whitespace,
        # meaning they are only used to separate other tokens within the language. Any number
        # of whitespace characters can appear, and the language does not use whitespace for
        # anything other than delimiting tokens.
        r"[\s]"
        if t.value == "\n":
            t.lexer.lineno += 1
            t.lexer.latest_newline = t.lexpos

    def t_ignore_COMMENT(self, t):
        # Comments (http://hl7.org/fhirpath/N1/#comments)
        # -------------------------------------------------------------------------------
        # FHIRPath defines two styles of comments, single-line, and multi-line.
        # - A single-line comment consists of two forward slashes, followed by any
        #   text up to the end of the line
        # - To begin a multi-line comment, the typical forward slash-asterisk token
        #   is used. The comment is closed with an asterisk-forward slash, and everything enclosed is ignored
        r"\/\*([\s\S]*?)\*\/|\/\/(.*)"
        for substring in ["//", "/*", "*/"]:
            t.value = t.value.replace(substring, "")
        t.value = t.value.strip()

    def t_CHOICE_ELEMENT(self, t):
        r"(?:\`[^\`]*\[x\]\`)|(?:(?:_|[a-zA-Z])[a-zA-Z0-9_]*\[x\])"
        if t.value.startswith("`"):
            t.value = self._decode_identifier_unicode(t.value)
        t.value = t.value.replace("[x]", "")
        return t

    def t_ENVIRONMENTAL_VARIABLE(self, t):
        # Environmental variable (http://hl7.org/fhirpath/N1/#environment-variables)
        # -------------------------------------------------------------------------------
        # A token introduced by a % refers to a value that is passed into the evaluation
        # engine by the calling environment.
        r"(?:\%[a-zA-Z][a-zA-Z0-9\-]*|\%\`[^\`]*\`)"
        if t.value.startswith("%`"):
            t.value = self._decode_identifier_unicode(t.value)
        return t

    def t_CONTEXTUAL_OPERATOR(self, t):
        # Contextual Operators (http://hl7.org/fhirpath/N1/#functions)
        # -------------------------------------------------------------------------------
        # Special elements within a funciton that refere to the input collection under evalution
        r"\$(\w*)?"
        return t

    def t_DATETIME(self, t):
        # DateTime (http://hl7.org/fhirpath/N1/#datetime)
        # -------------------------------------------------------------------------------
        # The Date type represents date and partial date values.
        # - The date literal is a subset of [ISO8601]:
        # - A date being with a @
        # - It uses the format YYYY-MM-DD format, though month and day parts are optional
        # - Months must be present if a day is present
        # The Time type represents time-of-day and partial time-of-day values.
        # - A time begins with a @T
        # - It uses the Thh:mm:ss.fff format
        r"@\d{4}(?:-\d{2}(?:-\d{2})?)?T(?:\d{2}(?:\:\d{2}(?:\:\d{2}(?:\.\d+)?)?)?(?:Z|[+-]\d{2}:\d{2})?)?"
        return t

    def t_DATE(self, t):
        # Date (http://hl7.org/fhirpath/N1/#date)
        # -------------------------------------------------------------------------------
        # The Date type represents date and partial date values.
        # - The date literal is a subset of [ISO8601]:
        # - A date being with a @
        # - It uses the format YYYY-MM-DD format, though month and day parts are optional
        # - Months must be present if a day is present
        r"@\d{4}(?:-\d{2}(?:-\d{2})?)?"
        return t

    def t_TIME(self, t):
        # Time (http://hl7.org/fhirpath/N1/#time)
        # -------------------------------------------------------------------------------
        # The Time type represents time-of-day and partial time-of-day values.
        # - A time begins with a @T
        # - It uses the Thh:mm:ss.fff format
        # - It cannot have a timezone offset (matched only to report it)
        r"\@T\d{2}(?:\:\d{2}(?:\:\d{2}(?:\.\d+)?)?(?:Z|[+-]\d{2}:\d{2})?)?"
        if re.search(r"(?:Z|[+-]\d{2}:\d{2})$", t.value):
            pos = t.lexpos - t.lexer.latest_newline
            raise FHIRPathLexingError(
                f"FHIRPath lexer error at {t.lexer.lineno}:{pos} - Time literals cannot have a timezone offset: {t.value}\n{_underline_error_in_fhir_path(t.lexer.lexdata, t.value, pos)}"
            )
        return t

    def t_NUMBER(self, t):
        r"\d+(?:L|\.\d+)?"
        if t.value.endswith("L"):
            t.value = int(t.value[:-1])
            t.type = "LONG"
        elif "." in t.value:
            # Decimal (http://hl7.org/fhirpath/N1/#decimal)
            # -------------------------------------------------------------------------------
            # Parsed as an exact decimal so that no binary floating-point rounding is introduced
            t.value = Decimal(t.value)
            t.type = "DECIMAL"
        else:
            # Integer (http://hl7.org/fhirpath/N1/#integer)
            # -------------------------------------------------------------------------------
            t.value = int(t.value)
            t.type = "INTEGER"
        return t

    def t_STRING(self, t):
        # String (http://hl7.org/fhirpath/N1/#string)
        # -------------------------------------------------------------------------------
        # The String type represents string values up to 231-1 characters in length. String
        # literals are surrounded by single-quotes and may use \-escapes to escape quotes
        # and represent Unicode characters
        r"\'((?:[^\'\\]|\\.)*)\'"
        # Drop only the delimiting quotes: an escaped quote may end the content
        t.value = self._decode_string_escapes(t.value[1:-1])
        return t

    def t_IDENTIFIER(self, t):
        # Identifiers (http://hl7.org/fhirpath/N1/#identifiers)
        # -------------------------------------------------------------------------------
        # Identifiers are used as labels to allow expressions to reference elements such
        # as model types and properties. FHIRPath supports two types of identifiers, simple
        # and delimited.
        # - A simple identifier is any alphabetical character or an underscore, followed by
        #   any number of alpha-numeric characters or underscores
        # - A delimited identifier is any sequence of characters enclosed in backticks ( ` ):
        r"(?:\`[^\`]*\`)|(?:(?:_|[a-zA-Z])[a-zA-Z0-9_]*)"
        value = (
            self._decode_identifier_unicode(t.value[1:-1])
            if t.value.startswith("`")
            else t.value
        )
        t.type = (
            "ROOT_NODE"
            if value in self.root_nodes  # type: ignore
            else self.reserved_words.get(t.value, "IDENTIFIER")
        )
        if t.type in self._INVOCABLE_OPERATORS and self._follows_dot(t):
            # After a `.` only an element or function can follow, so an operator
            # keyword there names an element (`Narrative.div`)
            t.type = "IDENTIFIER"
        elif t.type in self._IDENTIFIER_OPERATORS and not self._follows_operand(t):
            # A binary operator needs a left operand, so without one the keyword is the
            # identifier the grammar also allows it to be (`repeat(contains)`).
            t.type = "IDENTIFIER"
        t.value = value
        return t

    #: Keywords of binary operators that are not also function names (`is()`, `as()`,
    #: `contains()`, `ofType()`, ...), and so may name an element after a `.`.
    _INVOCABLE_OPERATORS = {"DIV", "MOD", "AND", "OR", "XOR", "IMPLIES"}

    #: Keywords of binary operators that the grammar also allows as identifiers
    #: (`as` and `is` are too, but there they name the type functions).
    _IDENTIFIER_OPERATORS = {"CONTAINS", "IN"}

    @staticmethod
    def _follows_operand(t) -> bool:
        """Whether the token *t* is preceded by the end of an operand (`name`, `)`, `'a'`,
        `` `a` ``, `{}`, `[i]`, a number), ignoring whitespace."""
        preceding = t.lexer.lexdata[: t.lexpos].rstrip()
        return bool(preceding) and (
            preceding[-1].isalnum() or preceding[-1] in "_)]}'`"
        )

    @staticmethod
    def _follows_dot(t) -> bool:
        """Whether the token *t* is preceded by a `.`, ignoring whitespace."""
        return t.lexer.lexdata[: t.lexpos].rstrip().endswith(".")

    def t_NOT_EQUAL(self, t):
        r"!="
        return t

    def t_NOT_EQUIVALENT(self, t):
        r"!~"
        return t

    def t_GREATER_EQUAL_THAN(self, t):
        r">="
        return t

    def t_LESS_EQUAL_THAN(self, t):
        r"<="
        return t

    def t_LESS_THAN(self, t):
        r"<"
        return t

    def t_GREATER_THAN(self, t):
        r">"
        return t

    def t_EQUAL(self, t):
        r"="
        return t

    def t_EQUIVALENT(self, t):
        r"~"
        return t

    def t_error_invalid_function(self, t):
        r"[a-zA-Z][a-zA-Z_0-9]*\((?:.*)?\)"
        t.value = t.value.split("(")[0]
        pos = t.lexpos - t.lexer.latest_newline
        raise FHIRPathLexingError(
            f'FHIRPath lexer error at {t.lexer.lineno}:{pos} - Invalid function: "{t.value}".\n{_underline_error_in_fhir_path(t.lexer.lexdata, t.value, pos)}'
        )

    def t_error_doublequote_string(self, t):
        r"\"([^\"]*)?\" "
        pos = t.lexpos - t.lexer.latest_newline
        raise FHIRPathLexingError(
            f"FHIRPath lexer error at {t.lexer.lineno}:{pos} - Double-quoted strings are not valid in FHIRPath: {t.value}\n{_underline_error_in_fhir_path(t.lexer.lexdata, t.value, pos)}"
        )

    def t_error(self, t):
        raise FHIRPathLexingError(
            f"FHIRPath lexer error at {t.lexer.lineno}:{t.lexpos - t.lexer.latest_newline} - Unexpected character: {t.value[0]}"
        )
