"""Helpers for loading and comparing the pinned FHIRPath specification cases."""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from contextlib import nullcontext
from copy import deepcopy
from dataclasses import dataclass, replace
from datetime import date, datetime, time, timedelta
from decimal import Decimal, InvalidOperation
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterator

from fhircraft import SUPPORTED_FHIR_RELEASES
from fhircraft.config import override_config
from fhircraft.fhir.path.engine.literals import Date, DateTime, Quantity, Time
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.path.utils import parse_fhirpath
from fhircraft.fhir.resources.base import FHIRBaseModel
from fhircraft.fhir.resources.base.primitives import FHIRPrimitiveModel
from fhircraft.fhir.resources.datatypes.registry import get_fhir_type
from tests.conformance.corpora.corpus import UPSTREAM, require_corpora

FHIR_TEST_CASES = UPSTREAM / "fhir-test-cases"
_WHITESPACE = re.compile(r"\s+")
_DATE_TYPO = re.compile(r"^(\d{4}):(\d{2})-(\d{2})")
_QUANTITY = re.compile(r"\s*(\S+)(?:\s+'(.*)')?\s*")
_DATETIME = re.compile(
    r"(?P<year>\d{4})(?:-(?P<month>\d{2})(?:-(?P<day>\d{2})"
    r"(?:T(?P<hour>\d{2})(?::(?P<minute>\d{2})"
    r"(?::(?P<second>\d{2})(?:\.(?P<fraction>\d+))?)?)?"
    r"(?P<zone>Z|[+-]\d{2}:\d{2})?)?)?)?"
)
_TIME = re.compile(
    r"T?(?P<hour>\d{2})(?::(?P<minute>\d{2})"
    r"(?::(?P<second>\d{2})(?:\.(?P<fraction>\d+))?)?"
    r"(?P<zone>Z|[+-]\d{2}:\d{2})?)?"
)


@dataclass(frozen=True)
class ExpectedOutput:
    type: str
    value: str


@dataclass(frozen=True)
class FHIRPathCase:
    release: str
    group: str
    name: str
    expression: str
    input_file: str | None
    outputs: tuple[ExpectedOutput, ...]
    invalid: str | None
    mode: str | None
    ordered: bool
    #: Expression selecting the focus the case's expression is evaluated on.
    context: str | None = None
    #: Declared static types of that focus (`Period|Timing`), for semantic checks.
    context_type: str | None = None
    #: Why the outputs differ from the corpus, if an erratum corrected them.
    erratum: str | None = None
    #: Mode of the group the case is in, which a case setting its own mode replaces.
    group_mode: str | None = None
    #: Whether the outputs are the result converted to a Boolean, as a predicate.
    predicate: bool = False

    @property
    def case_id(self) -> str:
        return f"{self.release}/{self.group}/{self.name}"


@dataclass(frozen=True)
class ResourceInput:
    model: FHIRBaseModel
    raw: dict[str, Any]


@dataclass(frozen=True)
class Erratum:
    """A correction to a corpus case whose expected outputs contradict the specification."""

    outputs: tuple[ExpectedOutput, ...]
    reason: str


_HOUR_ONLY_HIGH_BOUNDARY = Erratum(
    outputs=(ExpectedOutput("dateTime", "@2014-01-01T08:59:59.999-12:00"),),
    reason=(
        "The corpus treats `@2014-01-01T08` as `08:00`, so its minutes stay 00. "
        "FHIRPath allows hour-precision DateTimes, and the specification's own "
        "example gives `@2014-01-01T08.highBoundary(17) // @2014-01-01T08:59:59.999`."
    ),
)

#: Corrections to corpus cases, keyed by (group, name) and applied in every release.
ERRATA: dict[tuple[str, str], Erratum] = {
    ("HighBoundary", "HighBoundaryDateTimeMillisecond1"): _HOUR_ONLY_HIGH_BOUNDARY,
    ("HighBoundary", "HighBoundaryDateTimeMillisecond3"): _HOUR_ONLY_HIGH_BOUNDARY,
    ("testPlus", "testPlusDate19"): Erratum(
        outputs=(ExpectedOutput("dateTime", "@1973-12-25T00:00:00.100+10:00"),),
        reason=(
            "The R4 and R4B corpora drop the 0.1 second (`.000`). FHIRPath ignores "
            "the decimal portion of a time-valued quantity only above seconds, and "
            "the R5 corpus expects `.100`."
        ),
    ),
}


@dataclass(frozen=True)
class InputErratum:
    """A suite input replaced by another release's copy, which corrects it."""

    release: str
    reason: str


#: Corrections to suite inputs, keyed by input file and applied in every release.
INPUT_ERRATA: dict[str, InputErratum] = {
    "explanationofbenefit-example.json": InputErratum(
        release="R4B",
        reason=(
            "The R4 and R5 copies lack the elements an ExplanationOfBenefit requires "
            "(status, type, use, patient, ...); the R4B copy adds them."
        ),
    ),
}

#: Cases whose `strict` mode error only type checking reports: at runtime they
#: follow singleton evaluation, where a single String criterion counts as true.
_STRICT_TYPE_ERRORS = {("testIif", "testIif6")}


def _apply_erratum(case: FHIRPathCase) -> FHIRPathCase:
    erratum = ERRATA.get((case.group, case.name))
    if erratum is None:
        return case
    return replace(case, outputs=erratum.outputs, erratum=erratum.reason)


def _untyped_output_type(value: str) -> str:
    """The type of an output literal that R4 and R4B list without a `type`."""
    if value in ("true", "false"):
        return "boolean"
    if value.startswith("@T"):
        return "time"
    if value.startswith("@"):
        # A Date result matches through its implicit conversion to DateTime.
        return "dateTime"
    if _QUANTITY.fullmatch(value) and "'" in value:
        return "Quantity"
    return "decimal"


def _local_name(element: ET.Element) -> str:
    return element.tag.rsplit("}", 1)[-1]


def _walk_tests(
    element: ET.Element,
    release: str,
    groups: tuple[str, ...] = (),
    inherited_mode: str | None = None,
) -> Iterator[FHIRPathCase]:
    for child in element:
        tag = _local_name(child)
        if tag == "group":
            group_name = child.get("name", "unnamed")
            yield from _walk_tests(
                child,
                release,
                groups + (group_name,),
                child.get("mode", inherited_mode),
            )
        elif tag == "test":
            expression = next(
                (node for node in child if _local_name(node) == "expression"), None
            )
            if expression is None:
                raise ValueError(
                    f"FHIRPath case {child.get('name')!r} has no expression"
                )

            outputs = []
            for output in child:
                if _local_name(output) != "output":
                    continue
                value = "".join(output.itertext()).strip()
                outputs.append(
                    ExpectedOutput(
                        type=output.get("type") or _untyped_output_type(value),
                        value=value,
                    )
                )
            yield FHIRPathCase(
                release=release,
                group="/".join(groups),
                name=child.get("name", "unnamed"),
                expression="".join(expression.itertext()).strip(),
                input_file=child.get("inputfile"),
                outputs=tuple(outputs),
                invalid=expression.get("invalid"),
                # R4 and R4B set the mode of some cases on their expression.
                mode=expression.get("mode") or child.get("mode", inherited_mode),
                ordered=child.get("ordered", "true").lower() != "false",
                context=child.get("context"),
                context_type=child.get("contextType"),
                predicate=child.get("predicate", "false").lower() == "true",
                group_mode=inherited_mode,
            )


def load_fhirpath_cases() -> tuple[FHIRPathCase, ...]:
    """Load every pinned release suite after verifying its corpus is complete."""
    require_corpora()
    cases = []
    for release in SUPPORTED_FHIR_RELEASES:
        suite = (
            FHIR_TEST_CASES
            / release.lower()
            / "fhirpath"
            / (f"tests-fhir-{release.lower()}.xml")
        )
        root = ET.parse(suite).getroot()
        cases.extend(_apply_erratum(case) for case in _walk_tests(root, release))
    return tuple(cases)


def load_resource_input(release: str, input_file: str) -> ResourceInput:
    """Load one suite input into a release-specific model and a raw dictionary.

    An input that fails to load is parsed only once: the error is cached and
    raised again for every case that uses the input.
    """
    loaded = _load_resource_input(release, input_file)
    if isinstance(loaded, Exception):
        # Drop the previous raise's traceback so it does not grow with each case.
        raise loaded.with_traceback(None)
    return loaded


@lru_cache(maxsize=None)
def _load_resource_input(release: str, input_file: str) -> ResourceInput | Exception:
    try:
        return _read_resource_input(release, input_file)
    except Exception as error:
        return error


def _read_resource_input(release: str, input_file: str) -> ResourceInput:
    erratum = INPUT_ERRATA.get(input_file)
    source_release = erratum.release if erratum else release
    release_root = (FHIR_TEST_CASES / source_release.lower()).resolve()
    relative = Path(input_file)
    if (
        relative.is_absolute()
        or "\\" in input_file
        or any(part in ("", ".", "..") for part in input_file.split("/"))
    ):
        raise ValueError(f"Unsafe FHIRPath input path: {input_file!r}")

    source = (release_root / relative).resolve()
    if not source.is_relative_to(release_root):
        raise ValueError(
            f"FHIRPath input escapes its release directory: {input_file!r}"
        )
    text = source.read_text(encoding="utf-8")
    # Some upstream inputs break invariants on purpose (codesystem-example.xml repeats
    # a code, against csd-1); they are FHIRPath inputs, not validation cases.
    with override_config(validation_mode="lenient"):
        return _parse_resource_input(source, text, release)


def _parse_resource_input(source: Path, text: str, release: str) -> ResourceInput:
    if source.suffix.lower() == ".json":
        # Read decimals as `Decimal` so they keep the precision they are written with
        # (`9.5e2` has two significant digits, the float 950.0 has four).
        raw = json.loads(text, parse_float=Decimal)
        if not isinstance(raw, dict) or not isinstance(raw.get("resourceType"), str):
            raise ValueError(f"FHIRPath JSON input is not a resource: {source}")
        model_type = get_fhir_type(raw["resourceType"], release)
        model = model_type.model_validate_json(text)
    elif source.suffix.lower() == ".xml":
        root = ET.fromstring(text)
        model_type = get_fhir_type(_local_name(root), release)
        model = model_type.model_validate_xml(text)
        # `model_dump(mode="json")` returns decimals as floats, which drops their
        # precision; the JSON text keeps it.
        raw = json.loads(
            model.model_dump_json(by_alias=True, exclude_none=True),
            parse_float=Decimal,
        )
        if not isinstance(raw, dict):
            raise TypeError(f"FHIR model did not serialize to an object: {source}")
    else:
        raise ValueError(f"Unsupported FHIRPath input format: {source.suffix}")

    return ResourceInput(model=model, raw=raw)


def load_case_input(case: FHIRPathCase) -> ResourceInput | None:
    if case.input_file is None:
        return None
    return load_resource_input(case.release, case.input_file)


#: Suite modes that relax a FHIRPath rule, mapped to the configuration enabling it.
_MODE_CONFIG: dict[str, dict[str, Any]] = {
    # Typed names of type-choice elements (Observation.valueQuantity).
    "lenient/polymorphics": {"fhirpath_typed_choice_names": True},
}


def evaluate_case(
    case: FHIRPathCase,
    input_kind: str,
    resource: ResourceInput | None,
) -> list[Any]:
    options = _MODE_CONFIG.get(case.mode or "")
    with override_config(**options) if options else nullcontext():
        actual = _evaluate_case(case, input_kind, resource)
    return [_as_predicate(actual)] if case.predicate else actual


def _as_predicate(actual: list[Any]) -> bool:
    """The result of a `predicate` case converted to a Boolean.

    As the reference runners do, a single Boolean keeps its value, and any other
    result is true unless it is empty.
    """
    if len(actual) == 1 and isinstance(value := _unwrap_primitive(actual[0]), bool):
        return value
    return bool(actual)


def _evaluate_case(
    case: FHIRPathCase,
    input_kind: str,
    resource: ResourceInput | None,
) -> list[Any]:
    if input_kind not in {"model", "dict"}:
        raise ValueError(f"Unknown FHIRPath input kind: {input_kind!r}")

    if case.input_file is None:
        data: Any = None
        if input_kind == "model":
            return list(parse_fhirpath(case.expression)._evaluate_wrapped(data))
        environment = FHIRPathEnvironment.from_environmental(fhirRelease=case.release)
        return list(
            parse_fhirpath(case.expression)._evaluate_wrapped(data, environment)
        )

    if resource is None:
        raise ValueError(f"Missing input resource for {case.case_id}")
    if input_kind == "model":
        # Keep each evaluation independent of previous tests' model mutations. A deep
        # copy validates again; the input was validated when it was loaded, and
        # running its invariants for every case costs ten times the copy itself.
        with override_config(validation_mode="skip"):
            data = resource.model.model_copy(deep=True)
        environment = data._generate_fhirpath_environment()
    else:
        data = deepcopy(resource.raw)
        environment = FHIRPathEnvironment.from_environmental(fhirRelease=case.release)
    if case.context is None:
        return list(parse_fhirpath(case.expression)._evaluate_wrapped(data, environment))
    # The expression is evaluated on the nodes the context selects, while `%resource`
    # still names the input resource.
    focus = parse_fhirpath(case.context)._evaluate_wrapped(data, environment)
    return list(
        parse_fhirpath(case.expression).evaluate(
            focus, environment.with_fhir_environment(data)
        )
    )


def assert_case_outputs(case: FHIRPathCase, actual: list[Any]) -> None:
    """Assert typed expected values and provide case-level diagnostic context."""
    if not case.outputs:
        return

    context = (
        f"{case.case_id}\n"
        f"Expression: {case.expression}\n"
        f"Expected: {case.outputs!r}\n"
        f"Actual: {actual}"
    )
    if case.context:
        context += f"\nContext: {case.context}"
    if case.context_type:
        context += f"\nContext type: {case.context_type}"
    if case.erratum:
        context += f"\nErratum: {case.erratum}"
    if len(actual) != len(case.outputs):
        raise AssertionError(
            f"{context}\nExpected {len(case.outputs)} result(s), got {len(actual)}."
        )

    if case.ordered:
        for index, (value, expected) in enumerate(zip(actual, case.outputs)):
            mismatch = _output_mismatch(value, expected)
            if mismatch:
                raise AssertionError(f"{context}\nResult {index}: {mismatch}")
        return

    remaining = list(case.outputs)
    for value in actual:
        for index, expected in enumerate(remaining):
            if _output_mismatch(value, expected) is None:
                del remaining[index]
                break
        else:
            raise AssertionError(
                f"{context}\nUnexpected result with unordered outputs: {value!r}"
            )


def _unwrap_primitive(value: Any) -> Any:
    return value.value if isinstance(value, FHIRPrimitiveModel) else value


def _decimal(value: Any) -> Decimal:
    value = _unwrap_primitive(value)
    if isinstance(value, bool):
        raise TypeError("boolean is not a decimal result")
    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise TypeError(f"{value!r} is not numeric") from exc


def _expected_decimal(expected: ExpectedOutput) -> Decimal:
    return _decimal(expected.value)


def _format_second(value: Any) -> Decimal | None:
    return None if value is None else Decimal(str(value))


def _zone_signature(value: str | None) -> tuple[int, int] | None:
    if value is None:
        return None
    if value == "Z":
        return (0, 0)
    sign = -1 if value.startswith("-") else 1
    hours, minutes = value[1:].split(":")
    return sign * int(hours), sign * int(minutes)


def _normalize_temporal_text(value: str) -> str:
    value = _WHITESPACE.sub("", value.strip().removeprefix("@"))
    if match := _DATE_TYPO.match(value):
        value = (
            f"{match.group(1)}-{match.group(2)}-{match.group(3)}{value[match.end():]}"
        )
    return value


def _temporal_signature(kind: str, value: Any) -> tuple[Any, ...] | None:
    value = _unwrap_primitive(value)

    if kind == "date" and isinstance(value, Date):
        return value.year, value.month, value.day
    if kind == "dateTime" and isinstance(value, DateTime):
        return (
            value.year,
            value.month,
            value.day,
            value.hour,
            value.minute,
            _format_second(value.second),
            (
                (value.hour_shift, value.minute_shift)
                if value.hour_shift is not None
                else None
            ),
        )
    if kind == "time" and isinstance(value, Time):
        return (
            value.hour,
            value.minute,
            _format_second(value.second),
            (
                (value.hour_shift, value.minute_shift)
                if value.hour_shift is not None
                else None
            ),
        )
    if kind == "date" and isinstance(value, datetime):
        value = value.date()
    if kind == "date" and isinstance(value, date):
        return value.year, value.month, value.day
    if kind == "dateTime" and isinstance(value, datetime):
        offset = value.utcoffset()
        return (
            value.year,
            value.month,
            value.day,
            value.hour,
            value.minute,
            Decimal(value.second) + Decimal(value.microsecond) / Decimal(1_000_000),
            None if offset is None else _offset_signature(offset),
        )
    if kind == "time" and isinstance(value, time):
        offset = value.utcoffset()
        return (
            value.hour,
            value.minute,
            Decimal(value.second) + Decimal(value.microsecond) / Decimal(1_000_000),
            None if offset is None else _offset_signature(offset),
        )
    if not isinstance(value, str):
        return None

    text = _normalize_temporal_text(value)
    if kind == "time":
        match = _TIME.fullmatch(text)
        if match is None:
            return None
        groups = match.groupdict()
        second = groups["second"]
        if second is not None and groups["fraction"] is not None:
            second = f"{second}.{groups['fraction']}"
        return (
            int(groups["hour"]),
            int(groups["minute"]) if groups["minute"] else None,
            Decimal(second) if second else None,
            _zone_signature(groups["zone"]),
        )

    match = _DATETIME.fullmatch(text)
    if match is None:
        return None
    groups = match.groupdict()
    second = groups["second"]
    if second is not None and groups["fraction"] is not None:
        second = f"{second}.{groups['fraction']}"
    signature = (
        int(groups["year"]),
        int(groups["month"]) if groups["month"] else None,
        int(groups["day"]) if groups["day"] else None,
    )
    if kind == "date":
        if groups["hour"] is not None or groups["zone"] is not None:
            return None
        return signature
    return signature + (
        int(groups["hour"]) if groups["hour"] else None,
        int(groups["minute"]) if groups["minute"] else None,
        Decimal(second) if second else None,
        _zone_signature(groups["zone"]),
    )


def _offset_signature(offset: timedelta) -> tuple[int, int]:
    total_minutes = int(offset.total_seconds() // 60)
    sign = -1 if total_minutes < 0 else 1
    return sign * (abs(total_minutes) // 60), sign * (abs(total_minutes) % 60)


def _quantity_parts(value: Any) -> tuple[Decimal, str] | None:
    value = _unwrap_primitive(value)
    if isinstance(value, Quantity):
        return _decimal(value.value), value.unit or ""
    if getattr(value, "_type", None) == "Quantity":
        amount = getattr(value, "value", None)
        code = _unwrap_primitive(getattr(value, "code", None))
        unit = _unwrap_primitive(getattr(value, "unit", None))
        return _decimal(amount), str(code or unit or "")
    return None


def _expected_quantity(value: str) -> tuple[Decimal, str] | None:
    match = _QUANTITY.fullmatch(value)
    if match is None:
        return None
    return _decimal(match.group(1)), match.group(2) or ""


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float, Decimal)) and not isinstance(value, bool)


def _implicitly_converted(value: Any, value_type: str) -> Any:
    """*value* converted to the expected *value_type*, if FHIRPath converts it implicitly.

    Only the implicit conversions of the FHIRPath specification apply: Integer to
    Decimal, Integer or Decimal to Quantity (unit `'1'`), and Date to DateTime.
    Values without such a conversion are returned unchanged.
    """
    if value_type == "decimal" and isinstance(value, int) and not isinstance(value, bool):
        return Decimal(value)
    if value_type == "Quantity" and _is_number(value):
        return Quantity(value=value, unit="1")
    if value_type == "dateTime" and isinstance(value, (Date, date)) and not isinstance(
        value, datetime
    ):
        return DateTime(
            year=value.year,
            month=value.month,
            day=value.day,
            hour=None,
            minute=None,
            second=None,
            hour_shift=None,
            minute_shift=None,
        )
    return value


def _output_mismatch(actual: Any, expected: ExpectedOutput) -> str | None:
    value_type = expected.type
    value = _implicitly_converted(_unwrap_primitive(actual), value_type)

    if value_type == "boolean":
        type_matches = type(value) is bool
        expected_value: Any = expected.value.lower() == "true"
        actual_value: Any = value
    elif value_type == "integer":
        type_matches = isinstance(value, int) and not isinstance(value, bool)
        try:
            expected_value = int(expected.value)
        except ValueError:
            return f"invalid integer expectation {expected.value!r}"
        actual_value = value
    elif value_type == "decimal":
        type_matches = isinstance(value, (float, Decimal))
        try:
            expected_value = _expected_decimal(expected)
            actual_value = _decimal(value)
        except TypeError as exc:
            return f"expected decimal, got {type(value).__name__}: {exc}"
    elif value_type in {"string", "code", "id"}:
        type_matches = isinstance(value, str)
        expected_value = expected.value
        actual_value = value
    elif value_type in {"date", "dateTime", "time"}:
        expected_value = _temporal_signature(value_type, expected.value)
        actual_value = _temporal_signature(value_type, value)
        type_matches = expected_value is not None and actual_value is not None
    elif value_type == "Quantity":
        expected_value = _expected_quantity(expected.value)
        actual_value = _quantity_parts(value)
        type_matches = expected_value is not None and actual_value is not None
    else:
        return f"unsupported expected output type {value_type!r}"

    if not type_matches:
        return (
            f"expected type {value_type}, got {type(value).__name__} "
            f"with value {value!r}"
        )
    if actual_value != expected_value:
        return f"expected {expected_value!r}, got {actual_value!r}"
    return None


#: Suite modes of cases that need functions or services outside the FHIRPath engine.
_OPTIONAL_MODES = frozenset({"custom", "cda", "tx"})


def is_optional_mode(case: FHIRPathCase) -> bool:
    """Whether a case needs optional host features, by its own mode or its group's.

    A case in an optional group stays optional when it sets another mode: the
    `documentFunctions` group (`custom`) has cases in the `element` mode.
    """
    return case.mode in _OPTIONAL_MODES or case.group_mode in _OPTIONAL_MODES


def requires_static_analysis(case: FHIRPathCase) -> bool:
    """Whether a case expects an error that only static type checking reports.

    In the `semantic` mode an expression is checked against the declared types of
    its focus (`contextType`) before it runs, and the data it runs on would not raise.
    A few `strict` mode cases likewise expect a type error that evaluation does not
    raise.
    """
    if case.invalid != "semantic":
        return False
    return case.mode == "semantic" or (
        case.mode == "strict" and (case.group, case.name) in _STRICT_TYPE_ERRORS
    )
