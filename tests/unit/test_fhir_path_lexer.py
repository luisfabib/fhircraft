import pytest
from decimal import Decimal

from fhircraft.fhir.path.lexer import FHIRPathLexer, FHIRPathLexingError

token_test_cases = (
    # ---------- Contextual Operators ------------
    ("$", (("$", "CONTEXTUAL_OPERATOR"),)),
    ("$this", (("$this", "CONTEXTUAL_OPERATOR"),)),
    ("$index", (("$index", "CONTEXTUAL_OPERATOR"),)),
    ("$total", (("$total", "CONTEXTUAL_OPERATOR"),)),
    # -------- Environmental Operators -----------
    ("%resource", (("%resource", "ENVIRONMENTAL_VARIABLE"),)),
    ("%context", (("%context", "ENVIRONMENTAL_VARIABLE"),)),
    (
        "%`custom-named-variable`",
        (("%`custom-named-variable`", "ENVIRONMENTAL_VARIABLE"),),
    ),
    (r"%`\u006eame`", (("%`name`", "ENVIRONMENTAL_VARIABLE"),)),
    # ----------------- Symbols -----------------
    (".", ((".", "."),)),
    (",", ((",", ","),)),
    ("+", (("+", "+"),)),
    ("-", (("-", "-"),)),
    ("*", (("*", "*"),)),
    ("/", (("/", "/"),)),
    ("|", (("|", "|"),)),
    ("&", (("&", "&"),)),
    ("(", (("(", "("),)),
    (")", ((")", ")"),)),
    ("}", (("}", "}"),)),
    ("{", (("{", "{"),)),
    # ----------------- Escaped Unicode Strings ------------------
    ("'\"'", (('"', "STRING"),)),
    ("'\r'", (("\r", "STRING"),)),
    ("'\n'", (("\n", "STRING"),)),
    ("'\t'", (("\t", "STRING"),)),
    ("'\f'", (("\f", "STRING"),)),
    # ----------------- String escapes ------------------
    (r"'\''", (("'", "STRING"),)),
    (r"'1 \'wk\''", (("1 'wk'", "STRING"),)),
    (r"'\"'", (('"', "STRING"),)),
    (r"'\`'", (("`", "STRING"),)),
    (r"'\\'", (("\\", "STRING"),)),
    (r"'\/'", (("/", "STRING"),)),
    (r"'a\tb\nc\rd\fe'", (("a\tb\nc\rd\fe", "STRING"),)),
    (r"'\u002a'", (("*", "STRING"),)),
    (r"'\ud83d\ude00'", (("\U0001f600", "STRING"),)),
    # Other backslash sequences are kept, so that regular expressions keep their meaning
    (r"'\d+\.\s'", ((r"\d+\.\s", "STRING"),)),
    (r"'[^\\s\\.]'", ((r"[^\s\.]", "STRING"),)),
    # ----------------- Literals -----------------
    ("// comment line", ()),
    ("/* multiline \n comment */", ()),
    ("true", (("true", "BOOLEAN"),)),
    ("false", (("false", "BOOLEAN"),)),
    ("1", ((1, "INTEGER"),)),
    ("45", ((45, "INTEGER"),)),
    ("0L", ((0, "LONG"),)),
    ("45L", ((45, "LONG"),)),
    ("9223372036854775807L", ((9223372036854775807, "LONG"),)),
    ("-5L", (("-", "-"), (5, "LONG"))),
    (
        "-1",
        (
            ("-", "-"),
            (1, "INTEGER"),
        ),
    ),
    (
        " -13 ",
        (
            ("-", "-"),
            (13, "INTEGER"),
        ),
    ),
    (" 1.24 ", ((Decimal("1.24"), "DECIMAL"),)),
    (
        " -2.52 ",
        (
            ("-", "-"),
            (Decimal("2.52"), "DECIMAL"),
        ),
    ),
    ("@2024-01-02", (("@2024-01-02", "DATE"),)),
    ("@2024-01", (("@2024-01", "DATE"),)),
    ("@2024", (("@2024", "DATE"),)),
    ("@T14:30", (("@T14:30", "TIME"),)),
    ("@T14:30:14.559", (("@T14:30:14.559", "TIME"),)),
    ("@T14:30:14.0", (("@T14:30:14.0", "TIME"),)),
    (
        "@2014-01-02T14:30:13.346+02:30",
        (("@2014-01-02T14:30:13.346+02:30", "DATETIME"),),
    ),
    (
        "@2014-01-02T14:30-05:00",
        (("@2014-01-02T14:30-05:00", "DATETIME"),),
    ),
    (
        "@2014-01-02T14:30+05:30",
        (("@2014-01-02T14:30+05:30", "DATETIME"),),
    ),
    ("@2014-01-02T14:30Z", (("@2014-01-02T14:30Z", "DATETIME"),)),
    (
        "@2014-01-02T14:30:13-05:00",
        (("@2014-01-02T14:30:13-05:00", "DATETIME"),),
    ),
    ("@2014-01-02T14:30:00.25", (("@2014-01-02T14:30:00.25", "DATETIME"),)),
    ("@2014-01-02T14:30:00.123", (("@2014-01-02T14:30:00.123", "DATETIME"),)),
    ("@2014-01-02T14:30:00.05", (("@2014-01-02T14:30:00.05", "DATETIME"),)),
    ("@2014-01-02T14:30:00.1234", (("@2014-01-02T14:30:00.1234", "DATETIME"),)),
    (
        "@2014-01-02T14:30:00.0-05:00",
        (("@2014-01-02T14:30:00.0-05:00", "DATETIME"),),
    ),
    ("@2014-01-02T14:30:00.0", (("@2014-01-02T14:30:00.0", "DATETIME"),)),
    ("@2014-01-02T14:30:00", (("@2014-01-02T14:30:00", "DATETIME"),)),
    ("@2014-01-02T14:30", (("@2014-01-02T14:30", "DATETIME"),)),
    ("@2014T14", (("@2014T14", "DATETIME"),)),
    ("@2015-02-04T10Z", (("@2015-02-04T10Z", "DATETIME"),)),
    ("@2015-02-04T10+02:00", (("@2015-02-04T10+02:00", "DATETIME"),)),
    ("@2014T", (("@2014T", "DATETIME"),)),
    ("'string'", (("string", "STRING"),)),
    ("'123'", (("123", "STRING"),)),
    ("'12.34'", (("12.34", "STRING"),)),
    ("'test string'", (("test string", "STRING"),)),
    # ----------------- Identifiers -----------------
    ("parent", (("parent", "IDENTIFIER"),)),
    ("_parent", (("_parent", "IDENTIFIER"),)),
    ("parent12", (("parent12", "IDENTIFIER"),)),
    ("_parent12", (("_parent12", "IDENTIFIER"),)),
    ("_12345", (("_12345", "IDENTIFIER"),)),
    ("`parent`", (("parent", "IDENTIFIER"),)),
    ("`div`", (("div", "IDENTIFIER"),)),
    ("`parent name`", (("parent name", "IDENTIFIER"),)),
    ("parent.child", (("parent", "IDENTIFIER"), (".", "."), ("child", "IDENTIFIER"))),
    ("text.div", (("text", "IDENTIFIER"), (".", "."), ("div", "IDENTIFIER"))),
    ("a . mod", (("a", "IDENTIFIER"), (".", "."), ("mod", "IDENTIFIER"))),
    ("a.and", (("a", "IDENTIFIER"), (".", "."), ("and", "IDENTIFIER"))),
    ("4 div 2", ((4, "INTEGER"), ("div", "DIV"), (2, "INTEGER"))),
    ("a contains b", (("a", "IDENTIFIER"), ("contains", "CONTAINS"), ("b", "IDENTIFIER"))),
    ("(a) in b", (("(", "("), ("a", "IDENTIFIER"), (")", ")"), ("in", "IN"), ("b", "IDENTIFIER"))),
    ("'a' in b", (("a", "STRING"), ("in", "IN"), ("b", "IDENTIFIER"))),
    ("repeat(contains)", (("repeat", "IDENTIFIER"), ("(", "("), ("contains", "IDENTIFIER"), (")", ")"))),
    ("f(a, in)", (("f", "IDENTIFIER"), ("(", "("), ("a", "IDENTIFIER"), (",", ","), ("in", "IDENTIFIER"), (")", ")"))),
    ("a.contains", (("a", "IDENTIFIER"), (".", "."), ("contains", "IDENTIFIER"))),
    ("contains", (("contains", "IDENTIFIER"),)),
    ("parent.*", (("parent", "IDENTIFIER"), (".", "."), ("*", "*"))),
    (r"`\u006eame`", (("name", "IDENTIFIER"),)),
    (r"`caf\u00e9`", (("café", "IDENTIFIER"),)),
    (r"`\uD83D\uDE00`", (("😀", "IDENTIFIER"),)),
    (r"`é\u0061`", (("éa", "IDENTIFIER"),)),
    (r"`\u0060`", (("`", "IDENTIFIER"),)),
    (r"`\u006e\u0061me`", (("name", "IDENTIFIER"),)),
    (r"`\\u006e`", ((r"\\u006e", "IDENTIFIER"),)),
    (r"`\u0064iv`", (("div", "IDENTIFIER"),)),
    (r"`\u0076alue[x]`", (("`value`", "CHOICE_ELEMENT"),)),
    # -------------  Functions --------------
    ("where", (("where", "IDENTIFIER"),)),
    (
        "where(arg1,arg2)",
        (
            ("where", "IDENTIFIER"),
            ("(", "("),
            ("arg1", "IDENTIFIER"),
            (",", ","),
            ("arg2", "IDENTIFIER"),
            (")", ")"),
        ),
    ),
    ("first", (("first", "IDENTIFIER"),)),
    ("last", (("last", "IDENTIFIER"),)),
    ("tail", (("tail", "IDENTIFIER"),)),
    ("single", (("single", "IDENTIFIER"),)),
    ("extension", (("extension", "IDENTIFIER"),)),
    # --------------  Keywords ---------------
    ("div", (("div", "DIV"),)),
    ("mod", (("mod", "MOD"),)),
    ("and", (("and", "AND"),)),
    ("or", (("or", "OR"),)),
    ("xor", (("xor", "XOR"),)),
    ("implies", (("implies", "IMPLIES"),)),
    ("as", (("as", "AS"),)),
    ("is", (("is", "IS"),)),
    (">", ((">", "GREATER_THAN"),)),
    ("<", (("<", "LESS_THAN"),)),
    (">=", ((">=", "GREATER_EQUAL_THAN"),)),
    ("<=", (("<=", "LESS_EQUAL_THAN"),)),
    ("=", (("=", "EQUAL"),)),
    ("~", (("~", "EQUIVALENT"),)),
    ("!=", (("!=", "NOT_EQUAL"),)),
    ("!~", (("!~", "NOT_EQUIVALENT"),)),
    ("year", (("year", "CALENDAR_DURATION"),)),
    ("month", (("month", "CALENDAR_DURATION"),)),
    ("week", (("week", "CALENDAR_DURATION"),)),
    ("day", (("day", "CALENDAR_DURATION"),)),
    ("hour", (("hour", "CALENDAR_DURATION"),)),
    ("minute", (("minute", "CALENDAR_DURATION"),)),
    ("second", (("second", "CALENDAR_DURATION"),)),
    ("millisecond", (("millisecond", "CALENDAR_DURATION"),)),
    # -------------  Root Nodes --------------
    ("Observation", (("Observation", "ROOT_NODE"),)),
    ("Patient", (("Patient", "ROOT_NODE"),)),
    ("GenomicStudy", (("GenomicStudy", "ROOT_NODE"),)),
    ("`Observation`", (("Observation", "ROOT_NODE"),)),
    ("`Patient`", (("Patient", "ROOT_NODE"),)),
    (r"`\u0050atient`", (("Patient", "ROOT_NODE"),)),
)


@pytest.fixture(scope="module")
def lexer():
    return FHIRPathLexer()


@pytest.mark.parametrize("string, expected_token_info", token_test_cases)
def test_lexer(lexer, string, expected_token_info):
    tokens = list(lexer.tokenize(string))
    assert len(tokens) == len(expected_token_info)
    for token, (expected_value, expected_type) in zip(tokens, expected_token_info):
        assert token.type == expected_type
        assert token.value == expected_value


invalid_token_test_cases = (
    "'\"",
    "\"'",
    '`"',
    "`'",
    '"`',
    "'`",
    "?",
    "?",
    '"double quote string"',
    '`non closed back tick"',
    "$.foo.bar.#",
)


@pytest.mark.parametrize(
    "string",
    ["@T14:30:14.559+02:30", "@T14:30-05:00", "@T14:30+05:30", "@T14:30Z"],
)
def test_lexer__rejects_time_literal_with_timezone_offset(lexer, string):
    with pytest.raises(FHIRPathLexingError, match="cannot have a timezone offset"):
        list(lexer.tokenize(string))


@pytest.mark.parametrize(
    "string", [r"'\u+041'", r"'\u004'", r"'\u'", r"'\uZZZZ'", r"`\u12`"]
)
def test_lexer__rejects_incomplete_unicode_escape(lexer, string):
    with pytest.raises(FHIRPathLexingError, match="Invalid Unicode escape"):
        list(lexer.tokenize(string))


@pytest.mark.parametrize("string", invalid_token_test_cases)
def test_lexer_errors(lexer, string):
    with pytest.raises(FHIRPathLexingError):
        list(lexer.tokenize(string))
