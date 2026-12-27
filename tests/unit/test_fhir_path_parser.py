import operator

import pytest

from fhircraft.fhir.path.collection import FHIRPathCollection
from fhircraft.fhir.path.environment import FHIRPathEnvironment
import fhircraft.fhir.path.engine.collection as collection
import fhircraft.fhir.path.engine.combining as combining
from fhircraft.fhir.path.engine.additional import *
from fhircraft.fhir.path.engine.aggregates import *
from fhircraft.fhir.path.engine.boolean import *
from fhircraft.fhir.path.engine.comparison import *
from fhircraft.fhir.path.engine.conversion import *
from fhircraft.fhir.path.engine.core import *
from fhircraft.fhir.path.engine.environment import *
from fhircraft.fhir.path.engine.equality import *
from fhircraft.fhir.path.engine.existence import *
from fhircraft.fhir.path.engine.filtering import *
from fhircraft.fhir.path.engine.literals import *
from fhircraft.fhir.path.engine.math import *
from fhircraft.fhir.path.engine.navigation import *
from fhircraft.fhir.path.engine.strings import *
from fhircraft.fhir.path.engine.subsetting import *
from fhircraft.fhir.path.engine.types import *
from fhircraft.fhir.path.engine.utility import *
from fhircraft.fhir.path.lexer import FHIRPathLexer, FHIRPathLexingError
from fhircraft.fhir.path.parser import FHIRPathParser, FHIRPathParsingError

# Format: (string, expected_object)
parser_test_cases = (
    ("foo", Element("foo")),
    ("`foo`", Element("foo")),
    ("`div`", Element("div")),
    (r"`\u006eame`", Element("name")),
    (r"`\u0050atient`", RootElement("Patient")),
    (
        r"`\u0050atient`.`\u006eame`",
        Invocation(RootElement("Patient"), Element("name")),
    ),
    ("foo[1]", Invocation(Element("foo"), Index(1))),
    ("Observation", RootElement("Observation")),
    # ----------------------------------
    # Variables/Constants
    # ----------------------------------
    ("$this", ContextualThis()),
    ("$index", ContextualIndex()),
    ("$total", ContextualTotal()),
    ("%context", EnvironmentVariable("%context")),
    ("%sct", EnvironmentVariable("%sct")),
    ("%`custom-named-variable`", EnvironmentVariable("%`custom-named-variable`")),
    # ----------------------------------
    # Literals
    # ----------------------------------
    ("'string'", Literal("string")),
    ("'string with spaces'", Literal("string with spaces")),
    ("true", Literal(True)),
    ("false", Literal(False)),
    ("0.5", Literal(0.5)),
    ("12", Literal(12)),
    ("-12", Literal(-12)),
    ("0L", Literal(Long(0))),
    ("45L", Literal(Long(45))),
    ("+45L", Literal(Long(45))),
    ("-5L", Literal(Long(-5))),
    ("-9223372036854775808L", Literal(Long(-(2**63)))),
    ("9223372036854775807L", Literal(Long(2**63 - 1))),
    ("12 'mg'", Literal(Quantity(12, "mg"))),
    ("+12 'mg'", Literal(Quantity(12, "mg"))),
    ("12.5 'kg'", Literal(Quantity(12.5, "kg"))),
    ("+12.5 'kg'", Literal(Quantity(12.5, "kg"))),
    ("-12 'mg'", Literal(Quantity(-12, "mg"))),
    ("-12.5 'kg'", Literal(Quantity(-12.5, "kg"))),
    ("5L 'mg'", Literal(Quantity(5, "mg"))),
    ("5 days", Literal(Quantity(5, "days"))),
    ("@2024-01-01", Literal(Date("@2024-01-01"))),
    ("@2024-01", Literal(Date("@2024-01"))),
    ("@2024", Literal(Date("@2024"))),
    ("@T12:15:20.345", Literal(Time("@T12:15:20.345"))),
    ("@T12:15:20", Literal(Time("@T12:15:20"))),
    ("@T12:15", Literal(Time("@T12:15"))),
    ("@T12", Literal(Time("@T12"))),
    (
        "@2024-01-01T12:15:20.345+02:30",
        Literal(DateTime("@2024-01-01T12:15:20.345+02:30")),
    ),
    ("@2024-01-01T12:15:20.345", Literal(DateTime("@2024-01-01T12:15:20.345"))),
    ("@2024-01-01T12:15", Literal(DateTime("@2024-01-01T12:15"))),
    ("@2024-01-01T12", Literal(DateTime("@2024-01-01T12"))),
    # ----------------------------------
    # Invocations
    # ----------------------------------
    ("parent.child", Invocation(Element("parent"), Element("child"))),
    ("(parent.child)", Invocation(Element("parent"), Element("child"))),
    (
        "parent.child[1]",
        Invocation(Invocation(Element("parent"), Element("child")), Index(1)),
    ),
    (
        "parent.where(child = 'string')",
        Invocation(
            Element("parent"), Where(Equals(Element("child"), Literal("string")))
        ),
    ),
    (
        "parent.where(child = 1234)",
        Invocation(Element("parent"), Where(Equals(Element("child"), Literal(1234)))),
    ),
    (
        "parent.where(child > @2024)",
        Invocation(
            Element("parent"),
            Where(GreaterThan(Element("child"), Literal(Date("@2024")))),
        ),
    ),
    (
        "parent.where(child = @2024-12-01)",
        Invocation(
            Element("parent"),
            Where(Equals(Element("child"), Literal(Date("@2024-12-01")))),
        ),
    ),
    (
        "parent.where(child = @T12:05)",
        Invocation(
            Element("parent"), Where(Equals(Element("child"), Literal(Time("@T12:05"))))
        ),
    ),
    (
        "parent.where(child = @T12:05)",
        Invocation(
            Element("parent"), Where(Equals(Element("child"), Literal(Time("@T12:05"))))
        ),
    ),
    ("parent.value[x]", Invocation(Element("parent"), TypeChoice("value"))),
    # ----------------------------------
    # Subsetting functions
    # ----------------------------------
    ("parent.single()", Invocation(Element("parent"), Single())),
    ("parent.first()", Invocation(Element("parent"), First())),
    ("parent.last()", Invocation(Element("parent"), Last())),
    ("parent.tail()", Invocation(Element("parent"), Tail())),
    ("parent.skip(3)", Invocation(Element("parent"), Skip(3))),
    ("parent.take(3)", Invocation(Element("parent"), Take(3))),
    # ----------------------------------
    # Existence functions
    # ----------------------------------
    ("parent.empty()", Invocation(Element("parent"), Empty())),
    ("parent.exists()", Invocation(Element("parent"), Exists())),
    (
        "parent.all(parent.children)",
        Invocation(
            Element("parent"), All(Invocation(Element("parent"), Element("children")))
        ),
    ),
    (
        "parent.all($this = 'parent')",
        Invocation(Element("parent"), All(Equals(ContextualThis(), Literal("parent")))),
    ),
    ("parent.allTrue()", Invocation(Element("parent"), AllTrue())),
    ("parent.anyTrue()", Invocation(Element("parent"), AnyTrue())),
    ("parent.allFalse()", Invocation(Element("parent"), AllFalse())),
    ("parent.anyFalse()", Invocation(Element("parent"), AnyFalse())),
    (
        "parent.subsetOf(parent.children)",
        Invocation(
            Element("parent"),
            SubsetOf(Invocation(Element("parent"), Element("children"))),
        ),
    ),
    (
        "parent.supersetOf(parent.children)",
        Invocation(
            Element("parent"),
            SupersetOf(Invocation(Element("parent"), Element("children"))),
        ),
    ),
    ("parent.count()", Invocation(Element("parent"), Count())),
    ("parent.distinct()", Invocation(Element("parent"), Distinct())),
    ("parent.isDistinct()", Invocation(Element("parent"), IsDistinct())),
    # ----------------------------------
    # Filtering & Projection functions
    # ----------------------------------
    (
        "parent.where(child='name')",
        Invocation(Element("parent"), Where(Equals(Element("child"), Literal("name")))),
    ),
    (
        "parent.select($this.child)",
        Invocation(
            Element("parent"), Select(Invocation(ContextualThis(), Element("child")))
        ),
    ),
    (
        "parent.repeat($this.child)",
        Invocation(
            Element("parent"), Repeat(Invocation(ContextualThis(), Element("child")))
        ),
    ),
    # ----------------------------------
    # Combining functions
    # ----------------------------------
    (
        "parent.combine(mother)",
        Invocation(Element("parent"), combining.Combine(Element("mother"))),
    ),
    (
        "parent.union(mother)",
        Invocation(Element("parent"), combining.Union(Element("mother"))),
    ),
    # ----------------------------------
    # Type conversion functions
    # ----------------------------------
    (
        "parent.iif($this, 'value1', 'value2')",
        Invocation(
            Element("parent"),
            Iif(ContextualThis(), Literal("value1"), Literal("value2")),
        ),
    ),
    ("parent.toBoolean()", Invocation(Element("parent"), ToBoolean())),
    ("parent.convertsToBoolean()", Invocation(Element("parent"), ConvertsToBoolean())),
    ("parent.toInteger()", Invocation(Element("parent"), ToInteger())),
    ("parent.convertsToInteger()", Invocation(Element("parent"), ConvertsToInteger())),
    ("parent.toDate()", Invocation(Element("parent"), ToDate())),
    ("parent.convertsToDate()", Invocation(Element("parent"), ConvertsToDate())),
    ("parent.toDateTime()", Invocation(Element("parent"), ToDateTime())),
    (
        "parent.convertsToDateTime()",
        Invocation(Element("parent"), ConvertsToDateTime()),
    ),
    ("parent.toDecimal()", Invocation(Element("parent"), ToDecimal())),
    ("parent.convertsToDecimal()", Invocation(Element("parent"), ConvertsToDecimal())),
    ("parent.toQuantity()", Invocation(Element("parent"), ToQuantity())),
    (
        "parent.convertsToQuantity()",
        Invocation(Element("parent"), ConvertsToQuantity()),
    ),
    ("parent.toString()", Invocation(Element("parent"), ToString())),
    ("parent.convertsToString()", Invocation(Element("parent"), ConvertsToString())),
    ("parent.toTime()", Invocation(Element("parent"), ToTime())),
    ("parent.convertsToTime()", Invocation(Element("parent"), ConvertsToTime())),
    # ----------------------------------
    # String manipulation functions
    # ----------------------------------
    ("parent.indexOf('John')", Invocation(Element("parent"), IndexOf("John"))),
    ("parent.substring(0,12)", Invocation(Element("parent"), Substring(0, 12))),
    ("parent.startsWith('John')", Invocation(Element("parent"), StartsWith("John"))),
    ("parent.endsWith('John')", Invocation(Element("parent"), EndsWith("John"))),
    ("parent.contains('John')", Invocation(Element("parent"), Contains("John"))),
    ("parent.upper()", Invocation(Element("parent"), Upper())),
    ("parent.lower()", Invocation(Element("parent"), Lower())),
    (
        "parent.replace('John','James')",
        Invocation(Element("parent"), Replace("John", "James")),
    ),
    (
        "parent.replace('123','456')",
        Invocation(Element("parent"), Replace("123", "456")),
    ),
    (
        "parent.matches('^(?:John)')",
        Invocation(Element("parent"), Matches("^(?:John)")),
    ),
    (
        "parent.matches('^(?:John)','m')",
        Invocation(Element("parent"), Matches("^(?:John)", "m")),
    ),
    (
        "parent.matchesFull('^(?:John)')",
        Invocation(Element("parent"), MatchesFull("^(?:John)")),
    ),
    (
        "parent.matchesFull('^(?:John)','m')",
        Invocation(Element("parent"), MatchesFull("^(?:John)", "m")),
    ),
    (
        "parent.replaceMatches('^(?:John)','James')",
        Invocation(Element("parent"), ReplaceMatches("^(?:John)", "James")),
    ),
    (
        "parent.replaceMatches('^(?:John)','James','m')",
        Invocation(Element("parent"), ReplaceMatches("^(?:John)", "James", "m")),
    ),
    ("parent.length()", Invocation(Element("parent"), Length())),
    ("parent.toChars()", Invocation(Element("parent"), ToChars())),
    ("parent.encode('hex')", Invocation(Element("parent"), Encode("hex"))),
    ("parent.decode('hex')", Invocation(Element("parent"), Decode("hex"))),
    ("parent.escape('html')", Invocation(Element("parent"), Escape("html"))),
    ("parent.unescape('html')", Invocation(Element("parent"), Unescape("html"))),
    ("parent.join(',')", Invocation(Element("parent"), Join(Literal(",")))),
    ("parent.split(',')", Invocation(Element("parent"), Split(Literal(",")))),
    ("parent.trim()", Invocation(Element("parent"), Trim())),
    ("left & right ", Concatenation(Element("left"), Element("right"))),
    # ----------------------------------
    # Math functions
    # ----------------------------------
    ("parent.abs()", Invocation(Element("parent"), Abs())),
    ("parent.ceiling()", Invocation(Element("parent"), Ceiling())),
    ("parent.floor()", Invocation(Element("parent"), Floor())),
    ("parent.log(10)", Invocation(Element("parent"), Log(Literal(10)))),
    ("parent.sqrt()", Invocation(Element("parent"), Sqrt())),
    ("parent.exp()", Invocation(Element("parent"), Exp())),
    ("parent.ln()", Invocation(Element("parent"), Ln())),
    ("parent.power(2)", Invocation(Element("parent"), Power(Literal(2)))),
    ("parent.round()", Invocation(Element("parent"), Round())),
    ("parent.round(2)", Invocation(Element("parent"), Round(Literal(2)))),
    ("parent.truncate()", Invocation(Element("parent"), Truncate())),
    # ----------------------------------
    # Aggregation functions
    # ----------------------------------
    (
        "parent.aggregate($this + $total)",
        Invocation(
            Element("parent"), Aggregate(Addition(ContextualThis(), ContextualTotal()))
        ),
    ),
    (
        "parent.aggregate($this + $total, 0)",
        Invocation(
            Element("parent"),
            Aggregate(Addition(ContextualThis(), ContextualTotal()), Literal(0)),
        ),
    ),
    # ----------------------------------
    # Utility functions
    # ----------------------------------
    (
        "parent.trace('id', id)",
        Invocation(Element("parent"), Trace(Literal("id"), Element("id"))),
    ),
    ("now()", Now()),
    ("timeOfDay()", TimeOfDay()),
    ("today()", Today()),
    ("defineVariable('varName', 'B')", DefineVariable("varName", Literal("B"))),
    # ----------------------------------
    # Additional functions
    # ----------------------------------
    (
        "parent.extension('value')",
        Invocation(Element("parent"), Extension(Literal("value"))),
    ),
    (
        "parent.memberOf('value')",
        Invocation(Element("parent"), MemberOf(Literal("value"))),
    ),
    (
        "parent.subsumes('code')",
        Invocation(Element("parent"), Subsumes(Literal("code"))),
    ),
    (
        "parent.subsumedBy('code')",
        Invocation(Element("parent"), SubsumedBy(Literal("code"))),
    ),
    (
        "parent.comparable(12 'mg')",
        Invocation(Element("parent"), Comparable(Quantity(value=12, unit="mg"))),
    ),
    ("parent.resolve()", Invocation(Element("parent"), Resolve())),
    ("parent.hasValue()", Invocation(Element("parent"), HasValue())),
    ("parent.getValue()", Invocation(Element("parent"), GetValue())),
    ("parent.htmlChecks()", Invocation(Element("parent"), HtmlChecks())),
    ("parent.lowBoundary(3)", Invocation(Element("parent"), LowBoundary(Literal(3)))),
    ("parent.highBoundary(3)", Invocation(Element("parent"), HighBoundary(Literal(3)))),
    ("parent.precision()", Invocation(Element("parent"), Precision())),
    ("parent.pathname()", Invocation(Element("parent"), Pathname())),
    ("parent.pathname(true)", Invocation(Element("parent"), Pathname(Literal(True)))),
    ("parent.yearOf()", Invocation(Element("parent"), YearOf())),
    ("parent.monthOf()", Invocation(Element("parent"), MonthOf())),
    ("parent.dayOf()", Invocation(Element("parent"), DayOf())),
    ("parent.hourOf()", Invocation(Element("parent"), HourOf())),
    ("parent.minuteOf()", Invocation(Element("parent"), MinuteOf())),
    ("parent.secondOf()", Invocation(Element("parent"), SecondOf())),
    ("parent.millisecondOf()", Invocation(Element("parent"), MillisecondOf())),
    ("parent.timezoneOffsetOf()", Invocation(Element("parent"), TimezoneOffsetOf())),
    ("parent.dateOf()", Invocation(Element("parent"), DateOf())),
    ("parent.timeOf()", Invocation(Element("parent"), TimeOf())),
    ("parent.elementDefinition()", Invocation(Element("parent"), ElementDefinition())),
    (
        "parent.slice('url', 'name')",
        Invocation(Element("parent"), Slice(Literal("url"), Literal("name"))),
    ),
    (
        "parent.checkModifiers('modifier')",
        Invocation(Element("parent"), CheckModifiers(Literal("modifier"))),
    ),
    (
        "parent.conformsTo('valueset')",
        Invocation(Element("parent"), ConformsTo(Literal("valueset"))),
    ),
    (
        "parent.memberOf('valueset')",
        Invocation(Element("parent"), MemberOf(Literal("valueset"))),
    ),
    # ----------------------------------
    # Types Operators
    # ----------------------------------
    ("A is string", Is(Element("A"), TypeSpecifier("string"))),
    ("A is canonical", Is(Element("A"), TypeSpecifier("canonical"))),
    ("A is Observation", Is(Element("A"), TypeSpecifier("Observation"))),
    ("A is System.String", Is(Element("A"), TypeSpecifier("System.String"))),
    ("A is System.Patient", Is(Element("A"), TypeSpecifier("System.Patient"))),
    ("A as string", As(Element("A"), TypeSpecifier("string"))),
    ("A as System.String", As(Element("A"), TypeSpecifier("System.String"))),
    (
        "A.is(string)",
        Invocation(Element("A"), LegacyIs(TypeSpecifier("string"))),
    ),
    (
        "A.as(string)",
        Invocation(Element("A"), LegacyAs(TypeSpecifier("string"))),
    ),
    (
        "A.ofType(string)",
        Invocation(Element("A"), OfType(TypeSpecifier("string"))),
    ),
    ("A.type()", Invocation(Element("A"), Type())),
    # ----------------------------------
    # Boolean Operators
    # ----------------------------------
    ("A and B", And(Element("A"), Element("B"))),
    ("A or B", Or(Element("A"), Element("B"))),
    ("A xor B", Xor(Element("A"), Element("B"))),
    ("A implies B", Implies(Element("A"), Element("B"))),
    ("parent.not()", Invocation(Element("parent"), Not())),
    # ----------------------------------
    # Equality Operators
    # ----------------------------------
    ("A = B", Equals(Element("A"), Element("B"))),
    ("A != B", NotEquals(Element("A"), Element("B"))),
    ("A ~ B", Equivalent(Element("A"), Element("B"))),
    ("A !~ B", NotEquivalent(Element("A"), Element("B"))),
    # ----------------------------------
    # Comparison Operators
    # ----------------------------------
    ("A >= B", GreaterEqualThan(Element("A"), Element("B"))),
    ("A <= B", LessEqualThan(Element("A"), Element("B"))),
    ("A > B", GreaterThan(Element("A"), Element("B"))),
    ("A < B", LessThan(Element("A"), Element("B"))),
    # ----------------------------------
    # Math Operators
    # ----------------------------------
    ("2 + 3", Addition(Literal(2), Literal(3))),
    ("2+3", Addition(Literal(2), Literal(3))),
    ("A + B", Addition(Element("A"), Element("B"))),
    ("2 - 3", Subtraction(Literal(2), Literal(3))),
    ("2-3", Subtraction(Literal(2), Literal(3))),
    ("A - B", Subtraction(Element("A"), Element("B"))),
    ("2 - -3", Subtraction(Literal(2), Literal(-3))),
    ("-2 * 3", Multiplication(Literal(-2), Literal(3))),
    ("-A", Polarity("-", Element("A"))),
    ("+A", Polarity("+", Element("A"))),
    ("-A.B", Polarity("-", Invocation(Element("A"), Element("B")))),
    ("-A[0]", Polarity("-", Invocation(Element("A"), Index(Literal(0))))),
    ("-(2 + 3)", Polarity("-", Addition(Literal(2), Literal(3)))),
    ("-1.5.round(0)", Polarity("-", Invocation(Literal(Decimal("1.5")), Round(Literal(0))))),
    ("(-1.5).round(0)", Invocation(Literal(Decimal("-1.5")), Round(Literal(0)))),
    ("A * B", Multiplication(Element("A"), Element("B"))),
    ("A / B", Division(Element("A"), Element("B"))),
    ("A div B", Div(Element("A"), Element("B"))),
    ("A mod B", Mod(Element("A"), Element("B"))),
    # ----------------------------------
    # Collection Operators
    # ----------------------------------
    ("A | B", collection.Union(Element("A"), Element("B"))),
    ("A in B", collection.In(Element("A"), Element("B"))),
    ("A contains B", collection.Contains(Element("A"), Element("B"))),
    # ----------------------------------
    # Precedence
    # ----------------------------------
    ("A and B implies C", Implies(And(Element("A"), Element("B")), Element("C"))),
    (
        "A and B and C implies D",
        Implies(And(And(Element("A"), Element("B")), Element("C")), Element("D")),
    ),
    ("A implies B = C", Implies(Element("A"), Equals(Element("B"), Element("C")))),
    ("A > B = C", Equals(GreaterThan(Element("A"), Element("B")), Element("C"))),
    ("(A > B) = C", Equals(GreaterThan(Element("A"), Element("B")), Element("C"))),
    ("A > (B = C)", GreaterThan(Element("A"), Equals(Element("B"), Element("C")))),
    (
        "A and B.exists(C and D) implies (E and F)",
        Implies(
            And(
                Element("A"),
                Invocation(Element("B"), Exists(And(Element("C"), Element("D")))),
            ),
            And(Element("E"), Element("F")),
        ),
    ),
    (
        "B = 'b' or C = 'c'",
        Or(Equals(Element("B"), Literal("b")), Equals(Element("C"), Literal("c"))),
    ),
)


@pytest.fixture(scope="module")
def parser():
    return FHIRPathParser(lexer_class=lambda: FHIRPathLexer())


@pytest.mark.parametrize("string, expected_object", parser_test_cases)
def test_parser(parser, string, expected_object):
    assert parser.parse(string) == expected_object


@pytest.mark.parametrize(
    "expression, literal_type, value",
    [
        ("true", Boolean, True),
        ("12", Integer, 12),
        ("+12", Integer, 12),
        ("-12", Integer, -12),
        ("5L", Long, 5),
        ("+5L", Long, 5),
        ("-5L", Long, -5),
        ("12.5", Decimal, 12.5),
        ("+12.5", Decimal, 12.5),
        ("-12.5", Decimal, -12.5),
    ],
)
def test_parser_scalar_literals_use_types_and_evaluate(
    parser, expression, literal_type, value
):
    parsed = parser.parse(expression)

    assert isinstance(parsed.value, literal_type)
    assert parsed.evaluate(FHIRPathCollection(), FHIRPathEnvironment()) == [value]


def test_parser_preserves_long_suffix_in_string_representation(parser):
    assert str(parser.parse("-5L")) == "-5L"


@pytest.mark.parametrize(
    "expression",
    (
        "@2014-01-01",
        "@2014-01-01T10:00:00.000Z",
        "@2014-01T",
        "@T10:30",
        "4 days",
        "53 'km'",
    ),
)
def test_parser__string_representation_of_temporal_and_quantity_literals(
    parser, expression
):
    printed = str(parser.parse(expression))
    assert parser.parse(printed) == parser.parse(expression)


@pytest.mark.parametrize(
    "expression, function",
    (
        ("toLong()", "ToLong"),
        ("convertsToLong()", "ConvertsToLong"),
        ("toQuantity('m')", "ToQuantity"),
        ("convertsToQuantity('m')", "ConvertsToQuantity"),
        ("toDate('dd-MM-yyyy')", "ToDate"),
        ("convertsToDate('dd-MM-yyyy')", "ConvertsToDate"),
        ("toDateTime('yyyy')", "ToDateTime"),
        ("convertsToDateTime('yyyy')", "ConvertsToDateTime"),
    ),
)
def test_parser__conversion_functions_keep_their_arguments(parser, expression, function):
    parsed = parser.parse(expression)
    assert type(parsed).__name__ == function
    assert str(parsed) == expression


@pytest.mark.parametrize(
    "expression, expected",
    (
        ("1 + 2 * 3 + 4", [11]),
        ("10 - 6 / 2", [7.0]),
        ("1 + 7 div 2", [4]),
        ("1 + 7 mod 2", [2]),
        ("'a' & 'b' = 'ab'", [True]),
        ("(1 | 1 is Integer).count()", [2]),
        ("(1 + 1 is Integer)", [True]),
        ("-2 * 3", [-6]),
    ),
)
def test_parser__operators_follow_specification_precedence(
    parser, expression, expected
):
    parsed = parser.parse(expression)
    environment = FHIRPathEnvironment.from_environmental(fhirRelease="R5")
    assert parsed.evaluate(FHIRPathCollection(), environment) == expected


parser_error_cases = (
    ("*"),
    ("baz,bizzle"),
    ("9223372036854775808L"),
    ("-9223372036854775809L"),
)


@pytest.mark.parametrize("string", parser_error_cases)
def test_parser_catches_invalid_syntax(parser, string):
    with pytest.raises((FHIRPathParsingError, FHIRPathLexingError)):
        parser.parse(string)
