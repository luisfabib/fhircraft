# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

----------------- 

## v0.11.0 - 2026-12-30

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.11.0) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.10.0...0.11.0)

Fhircraft now conforms to the official HL7 FHIRPath v3.0.0 (STU 3) specification. A new conformance harness runs pinned HL7 test corpora, records every run and reports failures as issues, and the documentation shows the resulting conformance matrix. Fhircraft now passes all conformance criteria for R4, R4B and R5, on both FHIR models and raw dictionaries, apart from the cases that need optional host features or static type checking. The FHIRPath engine gains the remaining functions of the specification (`sort()`, `defineVariable()`, `type()`, `split()`, `join()`, `encode()`, the boundary and date/time component functions, ...) and many fixes to its operators, literals and conversions.

This release contains breaking changes. Type-choice elements (`value[x]`) are now a single model field holding the union of their allowed types, set through their typed names (`valueString`, `valueQuantity`, ...). FHIR decimals are stored as `decimal.Decimal` to keep the precision they are written with. FHIRPath is stricter where the specification requires it: typed names of type-choice elements, elements unknown to their input's type and order-dependent functions on `children()` and `descendants()` now raise errors, and each of these has a configuration option that restores the previous behaviour.

### Added

* Added pinned conformance corpora (the official FHIRPath and validator test cases, and the R4, R4B and R5 JSON and XML examples), downloaded with `python -m tests.conformance.corpora.fetch`, which checks each archive against the SHA-256 checksum in `tests/conformance/corpora/manifest.json` ([#456](https://github.com/luisfabib/fhircraft/pull/456), closes [#436](https://github.com/luisfabib/fhircraft/issues/436))
* Added a FHIRPath conformance suite (`tests/conformance/suites/test_fhirpath.py`), which runs the official HL7 FHIRPath test cases for R4, R4B and R5 against FHIR models and raw dictionaries, writes the results to a JSON ledger, and reports them as a Markdown matrix (`python -m tests.conformance.report`) and as issue drafts (`python -m tests.conformance.issues`) ([#546](https://github.com/luisfabib/fhircraft/pull/546), closes [#437](https://github.com/luisfabib/fhircraft/issues/437))
* Added a weekly (and manually triggered) GitHub workflow that runs the FHIRPath conformance suite, uploads its results and opens or updates issues labelled `conformance` for failed cases ([#546](https://github.com/luisfabib/fhircraft/pull/546))
* Added a Conformance section to the documentation, which explains how Fhircraft's conformance to the FHIR standards is tested and shows the FHIRPath v3.0.0 (STU 3) conformance matrix by test group and FHIR release, generated from a run of the official HL7 test suites during the documentation build and cached until the sources change. The `FHIRCRAFT_DOCS_CONFORMANCE` and `FHIRCRAFT_CONFORMANCE_LEDGER` environment variables control when the build runs the suite ([#687](https://github.com/luisfabib/fhircraft/pull/687), towards [#440](https://github.com/luisfabib/fhircraft/issues/440))
* Added a new documentation landing page, with an animated terminal example, feature previews and a FHIRPath v3.0.0 conformance badge ([#435](https://github.com/luisfabib/fhircraft/pull/435), [#687](https://github.com/luisfabib/fhircraft/pull/687))
* Added the `TypeChoice` field marker and the `TypeChoiceSpec`, `get_type_choices()` and `resolve_type_choice_name()` helpers in `fhircraft.fhir.resources.base` ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Added typing-only declarations of the typed names (`if TYPE_CHECKING:`) to generated models, so editors and type checkers accept `Observation(valueString=...)` and `observation.valueQuantity` ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Added `get_type_choice_name()` in `fhircraft.fhir.resources.base`, which returns the typed name a type-choice element's value is set through (e.g. `valueQuantity`) ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Added support for typed names in `model_copy(update=...)` (validated like an assignment), in `model_dump(include=..., exclude=...)`, in `del observation.valueQuantity`, and in `repr()` and `dir()` ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Added typed names to `model_json_schema()`: a type-choice element is described by one property per typed name, and a required element requires exactly one of them ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Added the `fhirpath_typed_choice_names` configuration option (and `FHIRCRAFT_FHIRPATH_TYPED_CHOICE_NAMES` environment variable) to accept typed names of type-choice elements in FHIRPath queries ([#651](https://github.com/luisfabib/fhircraft/pull/651))
* Added the `fhirpath_unknown_elements` configuration option (and `FHIRCRAFT_FHIRPATH_UNKNOWN_ELEMENTS` environment variable) to evaluate FHIRPath elements unknown to their input's type to an empty collection, and the `allow_unknown_elements()` context manager in `fhircraft.fhir.path.accessors` ([#659](https://github.com/luisfabib/fhircraft/pull/659), closes [#601](https://github.com/luisfabib/fhircraft/issues/601))
* Added the `fhirpath_unordered_subsetting` configuration option (and `FHIRCRAFT_FHIRPATH_UNORDERED_SUBSETTING` environment variable) to allow order-dependent FHIRPath functions on collections derived from `children()` and `descendants()`, and the `unordered` attribute of `FHIRPathCollection` ([#668](https://github.com/luisfabib/fhircraft/pull/668), fixes [#485](https://github.com/luisfabib/fhircraft/issues/485))
* Added the FHIRPath `Long` type: `Long` literals (`1L`), the `toLong()` and `convertsToLong()` functions, and its implicit conversions to and from the other System types ([#631](https://github.com/luisfabib/fhircraft/pull/631), [#655](https://github.com/luisfabib/fhircraft/pull/655))
* Added the FHIRPath `encode()` and `decode()` functions, with the `hex`, `base64`, `urlbase64` and `ascii` encodings ([#638](https://github.com/luisfabib/fhircraft/pull/638), fixes [#486](https://github.com/luisfabib/fhircraft/issues/486))
* Added the FHIRPath `escape()` and `unescape()` functions, with the `html` and `json` targets ([#639](https://github.com/luisfabib/fhircraft/pull/639), closes [#490](https://github.com/luisfabib/fhircraft/issues/490))
* Added the FHIRPath `split()` and `join()` functions ([#640](https://github.com/luisfabib/fhircraft/pull/640), fixes [#499](https://github.com/luisfabib/fhircraft/issues/499), [#528](https://github.com/luisfabib/fhircraft/issues/528), closes [#554](https://github.com/luisfabib/fhircraft/issues/554))
* Added the FHIRPath `trim()` function ([#641](https://github.com/luisfabib/fhircraft/pull/641), fixes [#538](https://github.com/luisfabib/fhircraft/issues/538), [#570](https://github.com/luisfabib/fhircraft/issues/570))
* Added the FHIRPath `matchesFull()` function ([#615](https://github.com/luisfabib/fhircraft/pull/615))
* Added the optional `flags` argument of the FHIRPath `matches()`, `matchesFull()` and `replaceMatches()` functions, which accepts `i` (case-insensitive), `m` (multiline) or both ([#584](https://github.com/luisfabib/fhircraft/pull/584), [#614](https://github.com/luisfabib/fhircraft/pull/614), [#615](https://github.com/luisfabib/fhircraft/pull/615), closes [#569](https://github.com/luisfabib/fhircraft/issues/569))
* Added the FHIRPath `defineVariable()` function ([#652](https://github.com/luisfabib/fhircraft/pull/652), closes [#462](https://github.com/luisfabib/fhircraft/issues/462))
* Added the FHIRPath `lowBoundary()` and `highBoundary()` functions for Decimal, Date, DateTime and Time values, with an optional precision, in `fhircraft.fhir.path.engine.utility` ([#652](https://github.com/luisfabib/fhircraft/pull/652), fixes [#459](https://github.com/luisfabib/fhircraft/issues/459), [#460](https://github.com/luisfabib/fhircraft/issues/460))
* Added the FHIRPath `precision()` function, and the `fraction_digits` attribute of the `Time` and `DateTime` literals, which records the number of fractional-second digits given ([#652](https://github.com/luisfabib/fhircraft/pull/652), closes [#461](https://github.com/luisfabib/fhircraft/issues/461))
* Added the FHIRPath `pathname()` function ([#652](https://github.com/luisfabib/fhircraft/pull/652))
* Added the FHIRPath `yearOf()`, `monthOf()`, `dayOf()`, `hourOf()`, `minuteOf()`, `secondOf()`, `millisecondOf()`, `timezoneOffsetOf()`, `dateOf()` and `timeOf()` functions ([#652](https://github.com/luisfabib/fhircraft/pull/652))
* Added the FHIRPath `sort()` function, which sorts a collection by its values or by key selectors, descending for a key selector prefixed with `-` (`Patient.name.sort(-family, given.first())`), with empty keys first, in the new `Sort` node in `fhircraft.fhir.path.engine.filtering` ([#676](https://github.com/luisfabib/fhircraft/pull/676), closes [#527](https://github.com/luisfabib/fhircraft/issues/527), [#571](https://github.com/luisfabib/fhircraft/issues/571))
* Added the FHIRPath `type()` function, which returns the `SimpleTypeInfo` or `ClassInfo` (in `fhircraft.fhir.path.type_structures`) of each item, with its `namespace`, `name` and `baseType` (`Patient.active.type().name` is `boolean`, `1.type().namespace` is `System`), and `TypeSpecifier.resolve()`, which gives the namespace and type a type specifier names ([#667](https://github.com/luisfabib/fhircraft/pull/667), closes [#540](https://github.com/luisfabib/fhircraft/issues/540))
* Added the optional `format` argument of the FHIRPath `toDate()`, `convertsToDate()`, `toDateTime()` and `convertsToDateTime()` functions, a template of date/time format codes (`'dd-MM-yyyy'`, `'MMM d, yyyy h:mm a'`, ...) for String inputs ([#655](https://github.com/luisfabib/fhircraft/pull/655))
* Added FHIRPath date/time arithmetic: `+` and `-` add or subtract time-valued quantities (`1 day`, `2 'h'`, ...) to or from Date, DateTime and Time values ([#596](https://github.com/luisfabib/fhircraft/pull/596), fixes [#591](https://github.com/luisfabib/fhircraft/issues/591))
* Added the FHIRPath polarity operators `+` and `-` on any expression (`-Observation.value`, `-(2 + 3)`), evaluated by the new `Polarity` node in `fhircraft.fhir.path.engine.math` ([#653](https://github.com/luisfabib/fhircraft/pull/653))
* Added the FHIRPath environment variables `%loinc` and `%sct`, and the dynamic `%vs-[name]` and `%ext-[name]` variables, which resolve to the canonical URL of the core value set or extension `[name]` unless set explicitly ([#666](https://github.com/luisfabib/fhircraft/pull/666), closes [#543](https://github.com/luisfabib/fhircraft/issues/543), [#549](https://github.com/luisfabib/fhircraft/issues/549), [#550](https://github.com/luisfabib/fhircraft/issues/550))
* Added the `EmptyCollection` node in `fhircraft.fhir.path.engine.core`, which the parser produces for the FHIRPath `{}` literal ([#563](https://github.com/luisfabib/fhircraft/pull/563), [#584](https://github.com/luisfabib/fhircraft/pull/584), fixes [#567](https://github.com/luisfabib/fhircraft/issues/567))
* Added the abstract `FHIRPathLiteral` base class of all FHIRPath literal types, with `to_python()` ([#631](https://github.com/luisfabib/fhircraft/pull/631))
* Added FHIRPath string representations to the `Date`, `DateTime`, `Time` and `Quantity` literals (`str(Date("@2020-01"))` is `2020-01`), and `CALENDAR_DURATIONS` and `format_decimal()` to `fhircraft.fhir.path.engine.literals` ([#655](https://github.com/luisfabib/fhircraft/pull/655))
* Added the `coded` attribute of the FHIRPath `Quantity` literal, which tells a UCUM unit from a FHIR unit text, and the `allow_unit_text` option of `to_fhirpath_literal()` and `to_common_fhirpath_type()` in `fhircraft.fhir.path.conversion` ([#657](https://github.com/luisfabib/fhircraft/pull/657))
* Added the `FHIRPathIncompatibleUnitsError` exception for quantities with incompatible units ([#617](https://github.com/luisfabib/fhircraft/pull/617))
* Added `FHIRPathEnvironment.context_collection()` and `scoped_context_collection()`, which return `%context` and `$this` as collections ([#561](https://github.com/luisfabib/fhircraft/pull/561), [#635](https://github.com/luisfabib/fhircraft/pull/635))
* Added the `requires_value` attribute of `FHIRPathFunction`, `FHIRPathCollection.with_values()` and `is_valueless_primitive()` in `fhircraft.fhir.path.collection`, and `ElementAccessor.element_value()` and `ElementAccessor.valueless_primitive()`, for FHIR primitives that have an `id` or extensions but no value ([#672](https://github.com/luisfabib/fhircraft/pull/672), closes [#469](https://github.com/luisfabib/fhircraft/issues/469))
* Added `ElementAccessor.typed_value()` and `FHIRPathCollectionItem.typed_value`, which give a raw JSON primitive the primitive model declared at its location ([#673](https://github.com/luisfabib/fhircraft/pull/673), closes [#467](https://github.com/luisfabib/fhircraft/issues/467))
* Added the `declared_types` attribute of `FHIRPathCollection`, which holds the FHIR model classes a type cast (`as`, `ofType()`) declares its items to have, and `models_lack()` in `fhircraft.fhir.path.accessors` ([#683](https://github.com/luisfabib/fhircraft/pull/683), fixes [#515](https://github.com/luisfabib/fhircraft/issues/515))

### Changed

* Changed type-choice elements from one field per type (`valueString`, `valueInteger`, ...) to one field named after the base name (`value`) annotated with the union of the allowed types, in all R4, R4B and R5 models, in factory-built models and in generated code. `model_fields` no longer lists the typed names ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Changed type-choice values to be validated only against the type named by their typed name, so `valueCode="x"` and `valueString="x"` give a `Code` and a `String` ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Changed typed-name attributes to read as `None` unless the value has exactly that type, and typed-name assignment to validate the value and replace any value of another type ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Changed the base name of a type-choice element to be read-only: `Observation(value=...)`, `observation.value = ...` and FHIRPatch writes to `Observation.value` raise an error that lists the typed names ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Changed FHIRPath navigation through typed names (`Observation.valueQuantity`) to return only values of that type and to construct and coerce values of that type on write ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Changed validation errors in type-choice values to be located at the typed name (`('component', 0, 'valueInteger', 'value')`), including errors raised by typed-name assignment, which are titled with the model name ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Changed required type-choice elements (minimum cardinality 1) to be required Pydantic fields like other required elements: the union has no `None`, there is no default, and a missing value is reported as `missing` in every validation mode, with a message that lists the typed names ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Changed the FHIR `decimal` primitive (`DecimalBase` and the R4, R4B and R5 `Decimal` models) to store a `decimal.Decimal` instead of a `float`, so a value keeps the precision it is written with (`1.50`). Floats are converted through their shortest representation (`0.1`), and booleans and non-finite values are rejected ([#654](https://github.com/luisfabib/fhircraft/pull/654))
* Changed `model_validate_json()` to read JSON numbers with a fraction or exponent as `decimal.Decimal`, and `model_dump_json()` to write decimals as JSON numbers with their precision (`1.50`, not `1.5` or `"1.50"`). `model_dump(mode="json")` returns decimals as an `int` (when written without fraction or exponent) or the nearest `float` ([#654](https://github.com/luisfabib/fhircraft/pull/654))
* Changed `to_decimal()` in `fhircraft.fhir.resources.datatypes.utils` to return a `decimal.Decimal` ([#654](https://github.com/luisfabib/fhircraft/pull/654))
* Changed the FHIRPath `Decimal` literal to derive from `decimal.Decimal` instead of `float`, so that FHIRPath decimal arithmetic is exact (`0.1 + 0.2 = 0.3`). Decimals must be finite and below 10^28 in absolute value, and `div` gives an Integer ([#643](https://github.com/luisfabib/fhircraft/pull/643), [#596](https://github.com/luisfabib/fhircraft/pull/596), fixes [#593](https://github.com/luisfabib/fhircraft/issues/593))
* Changed FHIRPath queries to address type-choice elements by their base name only, as FHIRPath for FHIR requires: `Observation.valueQuantity` now raises a `FHIRPathEvaluationError` suggesting `Observation.value.ofType(Quantity)`. FHIRPatch, the mapper and constraint validation keep accepting typed names ([#651](https://github.com/luisfabib/fhircraft/pull/651), fixes [#468](https://github.com/luisfabib/fhircraft/issues/468), [#607](https://github.com/luisfabib/fhircraft/issues/607))
* Changed FHIRPath to raise a `FHIRPathEvaluationError` for an element that the type of its input does not define (`Patient.namexyz`, `name.given1`), instead of returning an empty collection. Elements that exist but have no value still give an empty collection. Untyped dictionaries and objects, raw resources without a known FHIR release, the base name of a type-choice element (checked against all its types), elements declared as `Resource` (`Bundle.entry.resource`) and the results of `children()`, `descendants()` and `repeat()` are not checked, and constraint validation keeps such elements empty ([#659](https://github.com/luisfabib/fhircraft/pull/659), closes [#601](https://github.com/luisfabib/fhircraft/issues/601))
* Changed FHIRPath `first()`, `last()`, `tail()`, `skip()`, `take()` and the indexer to raise a `FHIRPathEvaluationError` on collections derived from `children()` or `descendants()` (`Patient.children().skip(1)`, `descendants().where(...).first()`), whose order the specification leaves undefined, unless the `fhirpath_unordered_subsetting` configuration option is set ([#668](https://github.com/luisfabib/fhircraft/pull/668), fixes [#485](https://github.com/luisfabib/fhircraft/issues/485))
* Changed the arguments of FHIRPath functions that are not scoped (string and math functions, `take()`, `skip()`, `combine()`, `union()`, `intersect()`, `exclude()`, `subsetOf()`, `supersetOf()`, `comparable()`, ...) to be evaluated against `%context`, or `$this` inside a scoped function, instead of the function's input, as the specification requires. `$this` is no longer redefined in their arguments, and `repeat()` and `iif()` no longer define `$index` ([#561](https://github.com/luisfabib/fhircraft/pull/561), [#635](https://github.com/luisfabib/fhircraft/pull/635), fixes [#559](https://github.com/luisfabib/fhircraft/issues/559))
* Changed FHIRPath type specifiers to be case-sensitive and to look up unqualified names in the FHIR model first and then in the System model, as the specification requires: `Patient.active.is(Boolean)` is now `false` (`Boolean` is `System.Boolean`, not `FHIR.boolean`), and `ofType(PositiveInt)` must be written `ofType(positiveInt)`. A name the System namespace does not define (`Patient.is(System.Patient)`) is now `false` instead of raising a `NameError` ([#667](https://github.com/luisfabib/fhircraft/pull/667), closes [#540](https://github.com/luisfabib/fhircraft/issues/540))
* Changed FHIRPath `is`, `as` and `ofType()` on raw dictionaries to use the type the FHIR model declares for a value, so `Patient.active.is(System.Boolean)` is `false` for a JSON `true` as it is for models, and `as` and `ofType()` keep the locations of their items ([#667](https://github.com/luisfabib/fhircraft/pull/667))
* Changed the FHIRPath conversion functions to follow the [Conversion](https://build.fhir.org/ig/HL7/FHIRPath/en/#conversion) section strictly. `toDate()`, `toDateTime()` and `toTime()` return `Date`, `DateTime` and `Time` values instead of strings, accept only strings in the specified formats in full (`'2014-02-01T10:00'.toDate()` and `'2014'.toTime()` are empty), and `toDate()` keeps the precision of a DateTime. `toInteger()`, `toLong()`, `toDecimal()` and `toString()` return typed FHIRPath values, `toInteger()` is empty outside the 32-bit range, and `toDecimal()` requires the whole string to be a number (`'1.5abc'` is empty) ([#643](https://github.com/luisfabib/fhircraft/pull/643), [#655](https://github.com/luisfabib/fhircraft/pull/655))
* Changed FHIRPath `toQuantity()` and `convertsToQuantity()` to read strings as `<number> '<UCUM unit>'` or `<number> <calendar duration>` (`'12.5 mg'` no longer converts), to give quantities without a unit the UCUM default unit `'1'`, and to convert FHIR Quantities only when they have a UCUM or calendar-units code ([#655](https://github.com/luisfabib/fhircraft/pull/655))
* Changed the FHIRPath conversion functions (`convertsToString()`, ...) on a FHIR primitive without a value to return an empty collection instead of `false` ([#672](https://github.com/luisfabib/fhircraft/pull/672), closes [#469](https://github.com/luisfabib/fhircraft/issues/469))
* Changed FHIRPath `iif()` to evaluate its criterion as a singleton, so a single non-Boolean item is true (`iif(1, 'a', 'b')` is `'a'`), and to raise for a criterion with several items ([#655](https://github.com/luisfabib/fhircraft/pull/655))
* Changed the FHIRPath `~` and `!~` operators to return `false` and `true` for quantities with incomparable units (`1 'kg' ~ 1 'm'`) instead of an empty collection ([#657](https://github.com/luisfabib/fhircraft/pull/657))
* Changed FHIRPath time literals with a timezone offset (`@T14:34:28Z`, `@T14:34:28+10:00`) to raise a `FHIRPathLexingError`, as time-of-day literals cannot have one. Time values from data or `toTime()` can still have a timezone ([#658](https://github.com/luisfabib/fhircraft/pull/658), closes [#504](https://github.com/luisfabib/fhircraft/issues/504))
* Changed the FHIRPath `children()` function and the criteria of `where()` to keep the locations of their items, so `children()` results have canonical paths and writable accessors ([#659](https://github.com/luisfabib/fhircraft/pull/659))
* Changed the FHIRPath `resolve()` function to keep the location of a contained resource it resolves to (`Observation.contained[0]`), so that `pathname()` and navigation from the result refer to the contained entry ([#652](https://github.com/luisfabib/fhircraft/pull/652))
* Changed the FHIRPath `descendants()` function to walk the element tree itself instead of using `repeat(children())`, so that it keeps descendants with equal values ([#679](https://github.com/luisfabib/fhircraft/pull/679))
* Changed `FHIRPathCollection.single()` to raise a `FHIRPathEvaluationError` instead of a `ValueError` for a collection of several items ([#634](https://github.com/luisfabib/fhircraft/pull/634), fixes [#603](https://github.com/luisfabib/fhircraft/issues/603))
* Changed the mapper `qty` transform to build quantity values as `decimal.Decimal` ([#654](https://github.com/luisfabib/fhircraft/pull/654))
* Changed the mapper `cast` transform to return dates and times as their FHIR strings ([#655](https://github.com/luisfabib/fhircraft/pull/655))
* Changed the mapper's implicit `cast()` to choose the target type with `convertsToDecimal()` and `convertsToDate()` instead of `is(Decimal)` and `is(Date)` ([#665](https://github.com/luisfabib/fhircraft/pull/665))
* Changed the mapper's source type conditions to pass the type name unchanged instead of title-casing it (which turned `HumanName` into `Humanname`) ([#667](https://github.com/luisfabib/fhircraft/pull/667))
* Changed the mapper `reference` transform to read the `resourceType` of its source directly instead of through FHIRPath ([#659](https://github.com/luisfabib/fhircraft/pull/659))
* Changed the FHIRPath user guide to refer to [FHIRPath v3.0.0 (STU 3)](https://hl7.org/fhirpath/en/) instead of the Normative Release v2.0.0 ([#687](https://github.com/luisfabib/fhircraft/pull/687))
* Changed the docs and release workflows to install the `dev` extras and download the pinned corpora, so that the documentation build can run the conformance suite ([#687](https://github.com/luisfabib/fhircraft/pull/687))
* Changed the FHIRPath conformance runner to evaluate cases on their declared `context`, to convert the results of `predicate` cases to a Boolean, to keep the host mode of a case's group, and to mark cases that need static type checking or optional host features as expected failures or skip them ([#674](https://github.com/luisfabib/fhircraft/pull/674), [#677](https://github.com/luisfabib/fhircraft/pull/677), [#680](https://github.com/luisfabib/fhircraft/pull/680), [#684](https://github.com/luisfabib/fhircraft/pull/684), closes [#465](https://github.com/luisfabib/fhircraft/issues/465), fixes [#509](https://github.com/luisfabib/fhircraft/issues/509), [#463](https://github.com/luisfabib/fhircraft/issues/463), closes [#458](https://github.com/luisfabib/fhircraft/issues/458), [#675](https://github.com/luisfabib/fhircraft/issues/675))
* Changed the FHIRPath conformance suite to cache input load errors, copy model inputs without revalidating them and report expected failures without tracebacks, which makes it run faster ([#685](https://github.com/luisfabib/fhircraft/pull/685))
* Moved the existing tests and fixtures to `tests/unit/`, next to the new `tests/conformance/` ([#456](https://github.com/luisfabib/fhircraft/pull/456))

### Removed

* Removed `validate_type_choice_element()` and `get_type_choice_value_by_base()` from `fhircraft.fhir.resources.validators`, along with the per-element type-choice validators and `value` properties of the generated models ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Removed the `LowBoundary` and `HighBoundary` classes from `fhircraft.fhir.path.engine.additional`, which are replaced by those in `fhircraft.fhir.path.engine.utility` ([#652](https://github.com/luisfabib/fhircraft/pull/652))
* Removed `docs/user-guide/conformance.md` and the `CONFORMANCE_MATRIX_PATH` variable it used, which are replaced by the Conformance section ([#687](https://github.com/luisfabib/fhircraft/pull/687))

### Fixed

* Fixed FHIRPath Decimal subtraction and `abs()` (`1.8 - 1.2`, `(-5.5).abs()`) raising a Python `TypeError` on Python builds without the C `_decimal` extension, where the `decimal` module falls back to its pure-Python implementation. ([#689](https://github.com/luisfabib/fhircraft/pull/689))
* Fixed ordinary fields that share a type-choice element's prefix (e.g. `SubstanceAmount.amountText` for `amount[x]`) being treated as part of the choice, which raised validation errors and leaked into the base-name property and FHIRPath `amount[x]` ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Fixed `valueId` never being checked by the R5 `ElementDefinition` type-choice validators, which listed the type as `id_` ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Fixed several values being settable at once by assigning different typed names after construction ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Fixed the factory dropping all but the last type's fixed-value, pattern and invariant validators of a type-choice element ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Fixed profiled types in a type-choice element producing typed names such as `valueSimpleQuantity` instead of `valueQuantity` ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Fixed `[x]` stripping in factory element names removing trailing `x` characters from the base name ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Fixed FHIRPatch rollback of a failed write to a type-choice element masking the original error ([#644](https://github.com/luisfabib/fhircraft/pull/644))
* Fixed nested complex values and primitive extensions being dumped in Python mode during `model_dump(mode="json")` and `model_dump_json()`, which left non-JSON values to Pydantic's fallback serialization ([#654](https://github.com/luisfabib/fhircraft/pull/654))
* Fixed `to_decimal()` in `fhircraft.fhir.resources.datatypes.utils` returning `None` for FHIR primitive models ([#654](https://github.com/luisfabib/fhircraft/pull/654))
* Fixed `model_dump_json()` and XML serialization writing a decimal with a very small exponent out in full (`1e-999999999` as a billion-character `0.000…1`). A decimal is written in fixed-point notation only up to 28 leading zeros, and otherwise in scientific notation (`1E-999999999`) ([#663](https://github.com/luisfabib/fhircraft/pull/663), closes [#500](https://github.com/luisfabib/fhircraft/issues/500))
* Fixed `model_validate_xml()` dropping the XHTML content of `Narrative.div` ([#546](https://github.com/luisfabib/fhircraft/pull/546))
* Fixed `model_validate_xml()` reading a resource held by a resource field (`Bundle.entry.resource`, `Parameters.parameter.resource`) as an empty resource of an arbitrary type. The resource now takes the type its XML element names (`<resource><Basic>...</Basic></resource>`) ([#678](https://github.com/luisfabib/fhircraft/pull/678))
* Fixed `model_validate_xml()` and `model_dump_xml()` skipping elements of fields renamed after Python keywords or builtins (`property`, `class`, `for`, ...), so that `ValueSet.compose.include.filter.property` was reported missing when read from XML ([#679](https://github.com/luisfabib/fhircraft/pull/679), fixes [#497](https://github.com/luisfabib/fhircraft/issues/497))
* Fixed the R4 `code` type alias also accepting `String`, so that FHIRPath took `code` elements of raw R4 dictionaries (`Patient.gender`) for `string` values and `Patient.gender.is(code)` was `false` ([#667](https://github.com/luisfabib/fhircraft/pull/667))
* Fixed the R4B constraints `sdf-24` and `sdf-25`, which call `length()` on an `ElementDefinition` instead of its `path` (an error in the published R4B expressions) ([#561](https://github.com/luisfabib/fhircraft/pull/561))
* Fixed the FHIRPath operator precedence of `*`, `/`, `div` and `mod` over `+`, `-` and `&`, and of `is` and `as` over `|`, which made `1 + 2 * 3 + 4` evaluate to `21` instead of `11` and `1 | 1 is Integer` parse as `(1 | 1) is Integer` ([#597](https://github.com/luisfabib/fhircraft/pull/597), [#662](https://github.com/luisfabib/fhircraft/pull/662), closes [#519](https://github.com/luisfabib/fhircraft/issues/519))
* Fixed FHIRPath polarity applying to signed number and quantity literals only, so expressions such as `-A`, `-A.B` and `-(2 + 3)` failed to parse, and negative quantities (`-12 'mg'`, `-12.5 'kg'`) failed to parse ([#590](https://github.com/luisfabib/fhircraft/pull/590), [#653](https://github.com/luisfabib/fhircraft/pull/653), fixes [#572](https://github.com/luisfabib/fhircraft/issues/572))
* Fixed FHIRPath DateTime and Time literals losing their fractional seconds and timezone (`@2015-02-04T14:34:28.123+10:00`, `Z`) ([#616](https://github.com/luisfabib/fhircraft/pull/616), fixes [#606](https://github.com/luisfabib/fhircraft/issues/606), [#609](https://github.com/luisfabib/fhircraft/issues/609))
* Fixed FHIRPath DateTime literals with an hour but no minutes rejecting a timezone (`@2015-02-04T10Z` failed to parse), and partial DateTime values not being matched ([#631](https://github.com/luisfabib/fhircraft/pull/631), [#677](https://github.com/luisfabib/fhircraft/pull/677), closes [#625](https://github.com/luisfabib/fhircraft/issues/625))
* Fixed FHIRPath resource names written as delimited identifiers (`` `Patient`.name ``) giving an empty collection, and delimited identifiers with Unicode escapes failing to tokenize ([#623](https://github.com/luisfabib/fhircraft/pull/623), fixes [#599](https://github.com/luisfabib/fhircraft/issues/599), [#600](https://github.com/luisfabib/fhircraft/issues/600))
* Fixed FHIRPath elements named like an operator keyword (`div`, `mod`, `and`, `or`, `xor`, `implies`) failing to parse after a `.`, so that `text.div.htmlChecks()` raised a `FHIRPathParsingError` ([#678](https://github.com/luisfabib/fhircraft/pull/678))
* Fixed FHIRPath elements named `contains` or `in` failing to parse where no left operand precedes them (`ValueSet.expansion.repeat(contains)` raised a `FHIRPathParsingError`) ([#679](https://github.com/luisfabib/fhircraft/pull/679))
* Fixed FHIRPath string literals keeping their escapes (`'1 \'wk\''` was `1 \'wk\`), which also left literal backslashes in the regular expressions of FHIR invariants (`'[^\\s\\.]'`). Backslash sequences that are not FHIRPath escapes (`'\d'`) are kept ([#655](https://github.com/luisfabib/fhircraft/pull/655))
* Fixed FHIRPath string literals and delimited identifiers with an incomplete Unicode escape (`'\u+041'`) raising a `JSONDecodeError` instead of a `FHIRPathLexingError` ([#658](https://github.com/luisfabib/fhircraft/pull/658), closes [#504](https://github.com/luisfabib/fhircraft/issues/504))
* Fixed `str()` on FHIRPath `Date`, `DateTime`, `Time` and `Quantity` literals, and on expressions containing them, recursing infinitely, and string literals with quotes or backslashes printing as invalid expressions ([#655](https://github.com/luisfabib/fhircraft/pull/655))
* Fixed FHIRPath function arguments and operator operands being evaluated in the caller's environment, which let variables leak out of their scope ([#652](https://github.com/luisfabib/fhircraft/pull/652))
* Fixed FHIRPath `intersect()` and `exclude()` keeping the result of their first evaluation, so that a reused expression returned stale results ([#561](https://github.com/luisfabib/fhircraft/pull/561))
* Fixed FHIRPath environment variables written as delimited identifiers (`` %`sct` ``) not being found, since their backticks were kept as part of the name ([#666](https://github.com/luisfabib/fhircraft/pull/666))
* Fixed the FHIRPath `+`, `-`, `*`, `/`, `div` and `mod` operators not returning an empty collection for an empty operand, and `div` by zero not returning an empty collection ([#596](https://github.com/luisfabib/fhircraft/pull/596), fixes [#595](https://github.com/luisfabib/fhircraft/issues/595))
* Fixed the FHIRPath `div` operator rounding negative quotients down instead of truncating them ([#596](https://github.com/luisfabib/fhircraft/pull/596), fixes [#594](https://github.com/luisfabib/fhircraft/issues/594))
* Fixed the FHIRPath `+` and `-` operators raising a Python `TypeError` for operands that cannot be combined, such as a date and an integer (`@1974-12-25 + 7`), a string and a number, or two dates. They now raise a `FHIRPathTypeError` ([#686](https://github.com/luisfabib/fhircraft/pull/686))
* Fixed the FHIRPath `-` operator raising a Python `TypeError` for Strings (`'a' - 'b'`) instead of a `FHIRPathTypeError` ([#677](https://github.com/luisfabib/fhircraft/pull/677), closes [#647](https://github.com/luisfabib/fhircraft/issues/647))
* Fixed FHIRPath `+` and `-` on a Date, DateTime or Time with a quantity that is not time-valued (`@1974-12-25 - 1 'cm'`) returning an empty collection. They now raise a `FHIRPathIncompatibleUnitsError`, while quantities of incompatible units still give an empty collection ([#677](https://github.com/luisfabib/fhircraft/pull/677), closes [#647](https://github.com/luisfabib/fhircraft/issues/647))
* Fixed FHIRPath date/time arithmetic raising a Python `TypeError` for decimal amounts that are not added in days or months (`@1973-12-25T00:00:00.000+10:00 + 0.1 's'`) ([#677](https://github.com/luisfabib/fhircraft/pull/677), closes [#625](https://github.com/luisfabib/fhircraft/issues/625))
* Fixed FHIRPath date/time arithmetic raising a Python `ValueError` or `OverflowError` when the result is beyond the range of dates and times (`@2020-01-01 + 100000 years`, or a huge duration). It now returns an empty collection ([#663](https://github.com/luisfabib/fhircraft/pull/663), closes [#500](https://github.com/luisfabib/fhircraft/issues/500))
* Fixed FHIRPath quantity arithmetic and ordering comparisons with incompatible units raising errors instead of returning an empty collection, and quantity multiplication failing for UCUM units with postfix powers (`m2`), which were not converted to Pint's exponent notation ([#617](https://github.com/luisfabib/fhircraft/pull/617), fixes [#608](https://github.com/luisfabib/fhircraft/issues/608), [#612](https://github.com/luisfabib/fhircraft/issues/612))
* Fixed FHIRPath arithmetic and comparisons on raw FHIR Quantity dictionaries (with a value, a code and a UCUM or calendar-units system), which now convert to FHIRPath quantities like Quantity models do ([#651](https://github.com/luisfabib/fhircraft/pull/651))
* Fixed FHIRPath expressions on decimals beyond the FHIRPath Decimal range (`1e999999999`, `1e-999999999`) raising errors. Such a value read from a resource can now be compared (`= 1` is `false`, `> 1` is `true`, `~ 1` is `false`, and a tiny value `~ 0` is `true`), while `+`, `-`, `*` and `/` on it, or on a Quantity with such an amount, return an empty collection, as `div`, `mod` and the math functions already did ([#663](https://github.com/luisfabib/fhircraft/pull/663), closes [#500](https://github.com/luisfabib/fhircraft/issues/500))
* Fixed FHIRPath `=`, `<`, `>`, `<=` and `>=` converting a Quantity whose amount is beyond the range of numbers (`1e999999999 'kg'`) to other units: they now return an empty collection, and `~` returns `false` ([#663](https://github.com/luisfabib/fhircraft/pull/663), closes [#500](https://github.com/luisfabib/fhircraft/issues/500))
* Fixed the FHIRPath `and`, `or`, `xor` and `implies` operators taking an empty operand as `false` instead of following the three-valued truth tables ([#618](https://github.com/luisfabib/fhircraft/pull/618), fixes [#602](https://github.com/luisfabib/fhircraft/issues/602))
* Fixed the FHIRPath `and`, `or`, `xor` and `implies` operators raising a `FHIRPathTypeError` for an operand that is a single non-Boolean item. By singleton evaluation, such an item is `true`, so `(true and 'foo').empty()` is `false` ([#677](https://github.com/luisfabib/fhircraft/pull/677), closes [#645](https://github.com/luisfabib/fhircraft/issues/645))
* Fixed the FHIRPath `not()` function treating a single non-Boolean item by its Python truthiness (`(0).not()` was `true`). By singleton evaluation, such an item is `true`, so `not()` returns `false` ([#658](https://github.com/luisfabib/fhircraft/pull/658), closes [#504](https://github.com/luisfabib/fhircraft/issues/504))
* Fixed the FHIRPath `=` and `!=` operators not returning an empty collection for an empty operand ([#619](https://github.com/luisfabib/fhircraft/pull/619))
* Fixed the FHIRPath `~` operator taking Booleans for numbers and comparing decimals exactly. Numbers are now compared rounded to the precision of the less precise one, so `0.0 ~ 0` and `4 ~ 4.004` are `true`, and Integers are equivalent to equal Decimals ([#619](https://github.com/luisfabib/fhircraft/pull/619), fixes [#611](https://github.com/luisfabib/fhircraft/issues/611))
* Fixed the FHIRPath `~` operator comparing quantities in different units exactly (`4 'g' ~ 4040 'mg'` was `false`). Like decimals, their amounts are now compared rounded to the precision of the less precise one, in the coarser unit ([#677](https://github.com/luisfabib/fhircraft/pull/677), closes [#626](https://github.com/luisfabib/fhircraft/issues/626))
* Fixed the FHIRPath `~` and `!~` operators returning an empty collection for quantities with incomparable units (`1 'kg' ~ 1 'm'`), and raising an error for units outside the UCUM registry (`1 'x' ~ 1 year`). Such quantities are not equivalent ([#657](https://github.com/luisfabib/fhircraft/pull/657))
* Fixed FHIRPath comparisons of a FHIR `date` with a FHIRPath Date, DateTime or Time literal raising a `TypeError` (`Patient.birthDate < now()`) ([#631](https://github.com/luisfabib/fhircraft/pull/631), fixes [#605](https://github.com/luisfabib/fhircraft/issues/605), [#613](https://github.com/luisfabib/fhircraft/issues/613))
* Fixed FHIRPath comparisons of Date, DateTime and Time values with different precisions always being empty. They are now compared precision by precision and are empty only when the result depends on a component one value lacks (`@2012 < @2013-01` is true, `now() > Patient.birthDate` works). DateTime and Time values with timezones are compared in UTC ([#657](https://github.com/luisfabib/fhircraft/pull/657), closes [#494](https://github.com/luisfabib/fhircraft/issues/494), [#495](https://github.com/luisfabib/fhircraft/issues/495), [#502](https://github.com/luisfabib/fhircraft/issues/502), [#503](https://github.com/luisfabib/fhircraft/issues/503), [#514](https://github.com/luisfabib/fhircraft/issues/514), [#537](https://github.com/luisfabib/fhircraft/issues/537))
* Fixed FHIRPath comparison and equality operators raising an error for FHIR Quantities without a UCUM code. Such quantities compare by their unit text, which matches the same unit text or UCUM unit, and quantities without a unit compare with each other ([#657](https://github.com/luisfabib/fhircraft/pull/657))
* Fixed FHIRPath `=`, `!=`, `<`, `>`, `<=`, `>=` and `comparable()` relating calendar durations to UCUM durations above weeks: `1 year = 1 'a'` and `1 month < 1 'mo'` now return an empty collection and `1 year.comparable(1 'a')` is `false`, while `1 year ~ 1 'a'` stays `true` ([#664](https://github.com/luisfabib/fhircraft/pull/664), closes [#457](https://github.com/luisfabib/fhircraft/issues/457))
* Fixed the FHIRPath `comparable()` function returning `false` instead of an empty collection for an empty argument, rejecting raw FHIR Quantities (JSON) and Quantities with a zero amount, and ignoring that unit text is only comparable with the same unit. It now takes quantities as the comparison operators do ([#664](https://github.com/luisfabib/fhircraft/pull/664), closes [#457](https://github.com/luisfabib/fhircraft/issues/457))
* Fixed the FHIRPath `=`, `~`, `!=` and `!~` operators comparing a FHIR Quantity in a raw dictionary as a plain dictionary, so that `Observation.value = 185 '[lb_av]'` was `false` on JSON input. A dictionary that a known FHIR model declares as a Quantity (or a profile of it) now compares like a Quantity model ([#661](https://github.com/luisfabib/fhircraft/pull/661), closes [#488](https://github.com/luisfabib/fhircraft/issues/488), [#489](https://github.com/luisfabib/fhircraft/issues/489))
* Fixed FHIRPath equality between a String and a Date, DateTime or Time raising an error when the String does not have the format of that type (a raw `birthDate` of `'1974-12-25'` compared with `@T12:14`). The values are now unequal; Strings with the format but invalid components (`'2024-02-30'`) still raise ([#658](https://github.com/luisfabib/fhircraft/pull/658), closes [#504](https://github.com/luisfabib/fhircraft/issues/504))
* Fixed the FHIRPath `is` and `as` operators, and the `is()` and `as()` functions, coercing values into FHIR primitive types. A value is now of a primitive type only if it already holds that type's value: `'1'.is(Integer)`, `true.is(Integer)` and `1.is(Decimal)` are false. The mapping language's source type conditions follow the same rule ([#665](https://github.com/luisfabib/fhircraft/pull/665))
* Fixed FHIRPath type specifiers that name no FHIR or System type (`Patient.gender.as(string1)`) raising a Python `NameError`. `is`, `as`, `ofType()` and the other type functions now raise a `FHIRPathEvaluationError` ([#681](https://github.com/luisfabib/fhircraft/pull/681), fixes [#497](https://github.com/luisfabib/fhircraft/issues/497))
* Fixed FHIRPath elements unknown to the type named by a type cast returning an empty collection when the cast leaves nothing (`(Observation.value as Period).unit` on a `Quantity` value). As for other unknown elements, they now raise a `FHIRPathEvaluationError` unless unknown elements are allowed; elements of that type (`(Observation.value as Period).start`) still give an empty collection ([#683](https://github.com/luisfabib/fhircraft/pull/683), fixes [#515](https://github.com/luisfabib/fhircraft/issues/515))
* Fixed the FHIRPath `|` operator and `union()` reordering their items, removing duplicates by Python equality instead of FHIRPath `=`, changing their input collections, and failing when an operand is empty ([#620](https://github.com/luisfabib/fhircraft/pull/620), [#652](https://github.com/luisfabib/fhircraft/pull/652), fixes [#581](https://github.com/luisfabib/fhircraft/issues/581))
* Fixed the FHIRPath `distinct()` and `isDistinct()` functions comparing items by Python hashing, which raised a `TypeError` for Dates, DateTimes and Times and missed equal values of different types (`1` and `1.0`). They now use FHIRPath `=` equality, `distinct()` keeps the last of each repeated value, and both return an empty collection when items cannot be compared (`@2020` and `@2020-01-01`) ([#660](https://github.com/luisfabib/fhircraft/pull/660), closes [#482](https://github.com/luisfabib/fhircraft/issues/482))
* Fixed the FHIRPath `intersect()` function keeping duplicates of the input collection (`1.combine(1).intersect(1)` gave two items) and matching items by Python equality. Items are now matched with FHIRPath `=` and each common value appears once ([#671](https://github.com/luisfabib/fhircraft/pull/671), fixes [#498](https://github.com/luisfabib/fhircraft/issues/498))
* Fixed the FHIRPath `repeat()` function never ending (`RecursionError`) when its projection yields items it has already returned (`(1 | 2).repeat($this)`, `Patient.name.repeat('test')`). As the specification requires, items equal to one already in the output are no longer added or projected again ([#679](https://github.com/luisfabib/fhircraft/pull/679))
* Fixed the FHIRPath `skip()` function dropping items for a count of zero or less, and failing for an empty count instead of returning an empty collection ([#632](https://github.com/luisfabib/fhircraft/pull/632), [#642](https://github.com/luisfabib/fhircraft/pull/642), fixes [#621](https://github.com/luisfabib/fhircraft/issues/621), [#622](https://github.com/luisfabib/fhircraft/issues/622), closes [#526](https://github.com/luisfabib/fhircraft/issues/526))
* Fixed the FHIRPath `take()` function failing for an empty count instead of returning an empty collection ([#637](https://github.com/luisfabib/fhircraft/pull/637), fixes [#582](https://github.com/luisfabib/fhircraft/issues/582), closes [#535](https://github.com/luisfabib/fhircraft/issues/535))
* Fixed the FHIRPath `substring()` function returning one character fewer than its length, and its handling of negative or zero lengths and of empty inputs, starts and lengths ([#562](https://github.com/luisfabib/fhircraft/pull/562), [#563](https://github.com/luisfabib/fhircraft/pull/563), fixes [#555](https://github.com/luisfabib/fhircraft/issues/555), [#556](https://github.com/luisfabib/fhircraft/issues/556), [#557](https://github.com/luisfabib/fhircraft/issues/557), [#558](https://github.com/luisfabib/fhircraft/issues/558))
* Fixed the FHIRPath `indexOf()` function raising an error for an empty argument instead of returning an empty collection (`'abc'.indexOf({})`) ([#636](https://github.com/luisfabib/fhircraft/pull/636), [#677](https://github.com/luisfabib/fhircraft/pull/677), fixes [#496](https://github.com/luisfabib/fhircraft/issues/496), closes [#646](https://github.com/luisfabib/fhircraft/issues/646))
* Fixed the FHIRPath `matches()` function requiring a match at the start of the string instead of anywhere in it, `.` not matching newlines, and an empty input or pattern not giving an empty collection ([#614](https://github.com/luisfabib/fhircraft/pull/614), fixes [#574](https://github.com/luisfabib/fhircraft/issues/574), [#575](https://github.com/luisfabib/fhircraft/issues/575), [#576](https://github.com/luisfabib/fhircraft/issues/576))
* Fixed the FHIRPath `replaceMatches()` function with an empty regular expression, which now returns the input string unchanged ([#584](https://github.com/luisfabib/fhircraft/pull/584), fixes [#568](https://github.com/luisfabib/fhircraft/issues/568))
* Fixed FHIRPath `replace()` and `replaceMatches()` raising an error instead of returning an empty collection when the pattern or substitution is empty ([#656](https://github.com/luisfabib/fhircraft/pull/656), fixes [#649](https://github.com/luisfabib/fhircraft/issues/649), [#650](https://github.com/luisfabib/fhircraft/issues/650))
* Fixed the FHIRPath `extension()` function accepting only a string literal as its URL. The URL may now be any expression that evaluates to a String, such as an environment variable (``Patient.birthDate.extension(%`ext-patient-birthTime`)``) or a concatenation, and an empty URL returns an empty collection ([#682](https://github.com/luisfabib/fhircraft/pull/682), fixes [#492](https://github.com/luisfabib/fhircraft/issues/492))
* Fixed the FHIRPath `htmlChecks()` function on strings returning `false` or an empty collection. As the specification requires, a `string` (or `markdown`, ...) is now checked as the content of a `div` ([#678](https://github.com/luisfabib/fhircraft/pull/678))
* Fixed the FHIRPath `htmlChecks()` function allowing block content in a `<p>` (`<p><table>...</table></p>`). A `<p>` may now contain only inline elements, so narratives that nest block content in a paragraph fail `txt-1` ([#678](https://github.com/luisfabib/fhircraft/pull/678))
* Fixed the FHIRPath `conformsTo()` function returning an empty collection, with a warning, for a structure it cannot resolve (`conformsTo('http://trash')`) and for an input of several items. As the specification requires, both now raise a `FHIRPathEvaluationError`, while an empty input still gives an empty collection ([#670](https://github.com/luisfabib/fhircraft/pull/670), closes [#479](https://github.com/luisfabib/fhircraft/issues/479))
* Fixed the FHIRPath math functions (`abs()`, `ceiling()`, `exp()`, `floor()`, `ln()`, `log()`, `power()`, `sqrt()`, ...) failing for an empty input or argument instead of returning an empty collection, `log()` rejecting Decimal bases, and `sqrt()` of a negative number not giving an empty collection ([#589](https://github.com/luisfabib/fhircraft/pull/589), fixes [#547](https://github.com/luisfabib/fhircraft/issues/547), [#548](https://github.com/luisfabib/fhircraft/issues/548), [#551](https://github.com/luisfabib/fhircraft/issues/551), [#552](https://github.com/luisfabib/fhircraft/issues/552), [#553](https://github.com/luisfabib/fhircraft/issues/553), [#573](https://github.com/luisfabib/fhircraft/issues/573), [#585](https://github.com/luisfabib/fhircraft/issues/585), [#586](https://github.com/luisfabib/fhircraft/issues/586), [#587](https://github.com/luisfabib/fhircraft/issues/587), [#588](https://github.com/luisfabib/fhircraft/issues/588))
* Fixed the FHIRPath `power()` function raising a `decimal.InvalidOperation` when no real number represents the result (`(-1).power(0.5)`). It now returns an empty collection ([#677](https://github.com/luisfabib/fhircraft/pull/677), closes [#648](https://github.com/luisfabib/fhircraft/issues/648))
* Fixed the FHIRPath `round()` function requiring its precision argument, so that `1.round()` failed to parse, and failing for an empty input. The precision is optional and defaults to 0, and an empty input gives an empty collection ([#583](https://github.com/luisfabib/fhircraft/pull/583), [#669](https://github.com/luisfabib/fhircraft/pull/669), fixes [#565](https://github.com/luisfabib/fhircraft/issues/565), [#566](https://github.com/luisfabib/fhircraft/issues/566), closes [#627](https://github.com/luisfabib/fhircraft/issues/627))
* Fixed the FHIRPath `round()` function raising an error for a negative precision and a `decimal.InvalidOperation` for a precision above 27 digits. A precision from 0 to 28 now rounds, and any other precision returns an empty collection ([#663](https://github.com/luisfabib/fhircraft/pull/663), closes [#500](https://github.com/luisfabib/fhircraft/issues/500))
* Fixed FHIRPath `div`, `mod` and math functions (`round()`, `abs()`, ...) on FHIR decimal values mixed with Python floats, and their results not being FHIRPath Decimals ([#654](https://github.com/luisfabib/fhircraft/pull/654))
* Fixed FHIRPath `toString()` returning empty for Date, DateTime and Time values, `inf` for decimals beyond the Decimal range, and quantities without the quotes of UCUM units (`1 'wk'`). Decimals keep their precision (`1.0`) and large exponents (`1E+999999999 'kg'`) ([#655](https://github.com/luisfabib/fhircraft/pull/655), fixes [#580](https://github.com/luisfabib/fhircraft/issues/580), closes [#536](https://github.com/luisfabib/fhircraft/issues/536))
* Fixed FHIRPath `toBoolean()` and `toInteger()` on Booleans and Integers giving Python booleans (`true.toInteger() = 1` was false), and `convertsToBoolean()` being true for integers other than 0 and 1 ([#655](https://github.com/luisfabib/fhircraft/pull/655))
* Fixed the unit argument of FHIRPath `toQuantity()` and `convertsToQuantity()` being ignored by the parser. Incommensurable units now give an empty result, and calendar durations convert with FHIRPath's factors (`182.5 days.toQuantity('a')` is `0.5 'a'`) ([#655](https://github.com/luisfabib/fhircraft/pull/655))
* Fixed FHIRPath `iif()` hiding the `$index` of the enclosing function from its arguments ([#655](https://github.com/luisfabib/fhircraft/pull/655))
* Fixed FHIRPath navigation of type-choice elements by their base name on raw dictionaries (`Observation.value` on a dictionary with `valueQuantity`), when the dictionary has a `resourceType` and `%fhirRelease` is set ([#651](https://github.com/luisfabib/fhircraft/pull/651), fixes [#468](https://github.com/luisfabib/fhircraft/issues/468), [#607](https://github.com/luisfabib/fhircraft/issues/607))
* Fixed FHIRPath navigation to the `id` and `extension` of primitives on raw dictionaries (`Patient.birthDate.extension`), which FHIR JSON keeps under the `_`-prefixed key (`_birthDate`, entry by entry for lists) ([#657](https://github.com/luisfabib/fhircraft/pull/657))
* Fixed FHIRPath navigation on raw dictionaries skipping primitives without a value (`"given": [null, "James"]` with `"_given": [{"extension": [...]}]`), so that `Patient.name.given.first().exists()` was `false` ([#672](https://github.com/luisfabib/fhircraft/pull/672), closes [#469](https://github.com/luisfabib/fhircraft/issues/469))
* Fixed FHIRPath functions and operators that need a value raising an error for FHIR primitives that have only an `id` or extensions (`Patient.name.given.first().length()`). Such a primitive is now taken as an empty collection by the string, math, conversion, boundary, precision and temporal component functions, and by the comparison, equality, math, boolean and polarity operators ([#672](https://github.com/luisfabib/fhircraft/pull/672), closes [#469](https://github.com/luisfabib/fhircraft/issues/469))
* Fixed FHIRPath operators and functions taking primitives of raw dictionaries for System values instead of the FHIR type their element declares, as on models: `Period.start <= Period.end` compared two dateTimes as strings, `start.lowBoundary()` took a `dateTime` for a `date`, and `Patient.birthDate + 1 day` raised an `AttributeError` ([#673](https://github.com/luisfabib/fhircraft/pull/673), closes [#467](https://github.com/luisfabib/fhircraft/issues/467))
* Fixed the FHIRPath `children()` function on raw dictionaries returning `resourceType` and the JSON primitive extensions (`_birthDate`) as children, and raising a `FHIRPathEvaluationError` for type-choice elements (`deceasedBoolean`) ([#668](https://github.com/luisfabib/fhircraft/pull/668))
* Fixed heading anchors of the conformance testing guide in the documentation, which were prefixed with a per-build counter ([#687](https://github.com/luisfabib/fhircraft/pull/687))

----------------- 


## v0.10.0 - 2026-11-28

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.10.0) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.9.0...0.10.0)

FHIRPath gets a friendlier interface for working with FHIR resources. Use `query()` to find values and `patch.*` to add, replace, delete, insert, or move elements directly on your models. Queries and validation are more reliable, with fixes to resource context, custom variables, collections, and unit conversion.

### Added

* Implemented FHIRPatch operations for adding, inserting, replacing, deleting, and moving resource elements ([#431](https://github.com/luisfabib/fhircraft/pull/431))
* Added a new interface for performing FHIRPatch operations on FHIR models through `patch.add`, `patch.delete`,`patch.replace`, `patch.insert`, and `patch.move` ([#431](https://github.com/luisfabib/fhircraft/pull/431))
* Implemented a new `FHIRPathEnvironment` cklass for managing environmental (`%`) and contextual (`$`) variables in low-level FHIRPath evaluations ([#432](https://github.com/luisfabib/fhircraft/pull/432))


### Changed 

* Changed FHIRPath queries on all Pydantic FHIR models to use `.query(expression)`, which now returns a `FHIRPathCollection` ([#431](https://github.com/luisfabib/fhircraft/pull/431))
* Renamed the `FHIRPath` abstract class to `FHIRPathNode` for clarity (internal) ([#431](https://github.com/luisfabib/fhircraft/pull/431)) 
* Improved the typing of the FHIRPath engine allowing the removal of some superfluous checks and code ([#431](https://github.com/luisfabib/fhircraft/pull/431))
* Commented out the mike@git+https://github.com/squidfunk/mike.git line in the docs extra dependencies in pyproject.toml, so it is no longer installed by default as a dev dependency ([#429](https://github.com/luisfabib/fhircraft/pull/429))
* Model queries and patch operations accept custom environment variables as keyword arguments, such as `myEnvVar="abc123"` for `%myEnvVar` ([#432](https://github.com/luisfabib/fhircraft/pull/432))
* Changed low-level evaluation to use the new `FHIRPathEnvironment` instead of a plain dictionary ([#432](https://github.com/luisfabib/fhircraft/pull/432))
* Renamed the Python attribute `AuditEventEntity.query` to `query_` in R4, R4B, and R5 to avoid a collision with the model's `query()` method, while retaining the `query` JSON alias ([#432](https://github.com/luisfabib/fhircraft/pull/432))

### Fixed 

* Fix error caused by alias in UCUM to Pint mapping after Pint upgrade ([#433](https://github.com/luisfabib/fhircraft/pull/433))
* Fixed `%context`, `%resource`, and `%rootResource` initialization and propagation for model queries, patches, contained resources, and invariant validation ([#432](https://github.com/luisfabib/fhircraft/pull/432))
* Fixed explicit environment bindings being overwritten by inferred defaults and corrected list-valued variables to behave as FHIRPath collections ([#432](https://github.com/luisfabib/fhircraft/pull/432))
* Fixed raw dictionary evaluation through `values()`, copied collections, repeated `combine()` and `union()` evaluations, and aggregate initialization with falsey values or empty input ([#432](https://github.com/luisfabib/fhircraft/pull/432))
* Fixed nested type filtering and element invariant context, including affected FHIR resource examples ([#432](https://github.com/luisfabib/fhircraft/pull/432))
* Prevented missing-variable errors from exposing environment values and removed unsolicited query output ([#432](https://github.com/luisfabib/fhircraft/pull/432))
  
### Removed

* Removed the legacy `fhirpath_*` query and update methods. Use `query()` and `patch.*` instead ([#431](https://github.com/luisfabib/fhircraft/pull/431))
* Removed the `create` optional argument in the (mostly) internal `FHIRPathNode.evaluate` calls ([#431](https://github.com/luisfabib/fhircraft/pull/431))
* Removed the old dictionary-based `environment` argument from FHIRPath methods; callers should pass variables as keyword arguments ([#432](https://github.com/luisfabib/fhircraft/pull/432))


----------------- 


## v0.9.0 - 2026-09-06

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.9.0) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.8.2...0.9.0)

This release focuses on stabilizing the public API footprint, unifying error handling, overhaul of core architecture, and polishing user and developer experience. It introduces several major breaking changes such as the re-introduction of the FHIR minimal cardinality translation into Pydantic field requiredness.

### Added
* Added a pluggable terminology service configuration and wired it into global config handling ([#396](https://github.com/luisfabib/fhircraft/pull/396), closes [#306](https://github.com/luisfabib/fhircraft/issues/306))
* Implemented the FHIRPath `memberOf()`, `subsumes()`, and `subsumedBy()` functions delegated to the plugged terminology service ([#396](https://github.com/luisfabib/fhircraft/pull/396), closes [#363](https://github.com/luisfabib/fhircraft/issues/363))
* Implemented the `conformsTo` FHIRPath function for core resources (profiles currently not supported) ([#396](https://github.com/luisfabib/fhircraft/pull/396), closes [#363](https://github.com/luisfabib/fhircraft/issues/363))
* Added and ensured `py.typed` is shipped in distributions so type information is preserved for downstream users. ([#391](https://github.com/luisfabib/fhircraft/pull/391), closes [#366](https://github.com/luisfabib/fhircraft/issues/366))
* Added a new source code generator module with new public interface and enhanced functionality ([#427](https://github.com/luisfabib/fhircraft/pull/427))
    - Exposed the code generation public interface as additional method of `FHIRModelFactory` for a single entrypoint for dynamic model and code generation. 
    - Added `generate_files(resources, split=True)`, which returns an in-memory mapping of filenames to source code for a full importable package, splitting every generated model (including inherited base classes and referenced types) into its own module with cross-file imports, or a single `models.py` when `split=False`.
    - Added `generate(resources, output_dir, split=True)`, which writes that package to disk, including a generated `__init__.py` that re-exports every model.
    - Added per-model import and dependency tracking to `ImportTracker`, enabling accurate, minimal imports for each file in a split package.
    - Added `generate_source()` which returns source as a single string (as the code generator did thus far).

* Added a unified entrypoint for all library exceptions and warnings `fhircraft.exceptions` which replaces the previous per-component exception modules ([#393](https://github.com/luisfabib/fhircraft/pull/393), closes [#380](https://github.com/luisfabib/fhircraft/issues/380))
* Added new package-wide base classes `FhircraftException` and `FhircraftWarning` for all exceptions and warnings raised by Fhircraft ([#393](https://github.com/luisfabib/fhircraft/pull/393))
* Added a full set of component exception hierarchies under `MapperException`, `FhirPathException`, `FactoryException`, and `PackageException` replacing most of the previously available exception classes ([#393](https://github.com/luisfabib/fhircraft/pull/393))
* Exposed `FHIRModelKind`, `FHIRPrimitiveModel`, and `StructureDefinitionRegistry` directly from `fhircraft.fhir.resources`, removing the need to reach into internal submodules ([#398](https://github.com/luisfabib/fhircraft/pull/398))
* Added `parse_fhirpath()` as an intuitive, thread-safe replacement for the old engine import function, using a singleton parser instance internally for better performance.  ([#398](https://github.com/luisfabib/fhircraft/pull/398), closes [#386](https://github.com/luisfabib/fhircraft/issues/386))
* Added `raise_on_errors` parameter to `load_resources_from_package`, allowing callers to opt into strict validation or continue loading despite individual file errors ([#398](https://github.com/luisfabib/fhircraft/pull/398))
* Declared explicit `__all__` lists in all subpackage modules (`fhircraft.fhir.resources`, `fhircraft.fhir.packages`, `fhircraft.fhir.mapper`, `fhircraft.fhir.path`), making the public/internal boundary unambiguous. ([#398](https://github.com/luisfabib/fhircraft/pull/398), closes [#375](https://github.com/luisfabib/fhircraft/issues/375))
* Exposed `fhir_release` as a public instance attribute on `FHIRStructureMapper`, making the configured FHIR release inspectable after construction ([#398](https://github.com/luisfabib/fhircraft/pull/398))

* Added a new `SUPPORTED_FHIR_RELEASES` constant to the public package API as a single source of truth for supported releases. ([#399](https://github.com/luisfabib/fhircraft/pull/399), closes [#395](https://github.com/luisfabib/fhircraft/issues/395))
* Added a shared `FHIRRelease` type alias in utilities for stronger typing across FHIR-release-aware components ([#399](https://github.com/luisfabib/fhircraft/pull/399))
* Added explicit unsupported-release validation in mapper interface and mapping parser initialization ([#399](https://github.com/luisfabib/fhircraft/pull/399))
* Migrated the documentation to Zensical. Added `zensical.toml` with full site metadata, navigation, and theme settings; and improved documentation organization and generation with new framework ([#403](https://github.com/luisfabib/fhircraft/pull/403))
* Introduced versioning of the documentation through the Zensical fork of `mike` ([#411](https://github.com/luisfabib/fhircraft/pull/411))

### Changed

- Exposed `R4`, `R4B`, and `R5` as top-level exports from `fhircraft` as the new public API to access built-in models ([#424](https://github.com/luisfabib/fhircraft/pull/424))
* Required FHIR elements (those with `min ≥ 1`) now raise a `ValidationError` when absent from a resource instance . The `Optional[T]` annotation and `default=None` are no longer applied to non-polymorphic required fields in dynamically-built models. Type-choice (`[x]`) elements remain optional. All built-in models have been adapted. ([#409](https://github.com/luisfabib/fhircraft/pull/391), closes [#407](https://github.com/luisfabib/fhircraft/issues/407))
* Rewrote multiple critical components (`FHIRBaseModel`) as modular components to improve readability, maintainability and test coverage ([#357](https://github.com/luisfabib/fhircraft/pull/357))
* Rewrote the code generator as modular components instead of one monolithic module, and added extensive unit test coverage for each improving stability and performance ([#427](https://github.com/luisfabib/fhircraft/pull/427)) 
* Renamed `FhirBaseModelKind` to `FHIRModelKind` ([#357](https://github.com/luisfabib/fhircraft/pull/357))
* Updated the project's logo to feel simpler and modern ([#389](https://github.com/luisfabib/fhircraft/pull/389))
* Updated and improved the documentation ([#390](https://github.com/luisfabib/fhircraft/pull/390)) 
* Dropped support for Python 3.10 (EOL) and ensured Python 3.11 through 3.14 are supported and tested  ([#391](https://github.com/luisfabib/fhircraft/pull/391), closes [#369](https://github.com/luisfabib/fhircraft/issues/369))
* Tightened the  lower bounds for development dependencies and the `requests` dependency ([#392](https://github.com/luisfabib/fhircraft/pull/392), closes [#372](https://github.com/luisfabib/fhircraft/issues/372))
* Replaced all `assert` statements used for runtime validation with explicit `raise` calls using specific exception types, making them non-bypassable with `-O` optimisation flags ([#393](https://github.com/luisfabib/fhircraft/pull/393), fixes [#359](https://github.com/luisfabib/fhircraft/issues/359))
* Updated all FHIR validators to now raise `PydanticCustomError` (with a `fhir_<key>` type string) instead of `AssertionError` for better traceability ([#393](https://github.com/luisfabib/fhircraft/pull/393))
* Replaced all generic warnings during validation with the new `FhirValidationWarning` category ([#393](https://github.com/luisfabib/fhircraft/pull/393), fixes [#370](https://github.com/luisfabib/fhircraft/issues/370))
* Tightened all shallow `except Exception:` (and equivalent) clauses to `except (Exception,):` to avoid re-raising `SystemExit` and `KeyboardInterrupt` ([#393](https://github.com/luisfabib/fhircraft/pull/393), fixes [#364](https://github.com/luisfabib/fhircraft/issues/364))
* Updated the FHIRPath `slice()` function to always return an empty collection rather than raising a `NotImplementedError` (as noted in the official specification) ([#396](https://github.com/luisfabib/fhircraft/pull/396), closes [#363](https://github.com/luisfabib/fhircraft/issues/363)) 
* Fixed multiple FHIRPath FHIR-specific functions that permanently raised `NotImplementedError` ([#396](https://github.com/luisfabib/fhircraft/pull/396)) 
* Renamed `FhircraftConfig.mode` to `FhircraftConfig.validation_mode` to align the config field with the `validation_mode` keyword already accepted by `configure()` and `override_config()` ([#398](https://github.com/luisfabib/fhircraft/pull/398), closes [#368](https://github.com/luisfabib/fhircraft/issues/368))
* Standardised all `FHIRPath*` exception and class names to use the full uppercase `FHIR` acronym (e.g. `FhirPathParser` → `FHIRPathParser`, `FhirPathError` → `FHIRPathError`) ([#398](https://github.com/luisfabib/fhircraft/pull/398))
* Replaced `import_fhirpath_engine()` with the new `parse_fhirpath()` function ([#386](https://github.com/luisfabib/fhircraft/pull/398), closes [#386](https://github.com/luisfabib/fhircraft/issues/386))
* Replaced bare `Exception` raises in `FHIRStructureMapper.map()` and `parse()` with typed `MapperExecutionError` and `MapperParsingError` respectively ([#386](https://github.com/luisfabib/fhircraft/pull/398), closes [#381](https://github.com/luisfabib/fhircraft/issues/381))
* Replaced bare `RuntimeError` raises in `load_resources_from_package` with typed `PackageValidationError`, giving callers a stable exception contract ([#398](https://github.com/luisfabib/fhircraft/pull/398))
* Downgraded the empty-result case in package loading from a hard `PackageValidationError` to a `PackageValidationWarning`, allowing terminology-only packages to load without error ([#398](https://github.com/luisfabib/fhircraft/pull/398))
* Replaced all `print()` calls in the packages module with `warnings.warn()` using the `PackageValidationWarning` category ([#398](https://github.com/luisfabib/fhircraft/pull/398))
* Replaced the `__getattr__` lazy-dispatch in `__init__.py` with straightforward direct imports, and expanded `__all__` to explicitly declare all 12 public symbols ([#398](https://github.com/luisfabib/fhircraft/pull/398), closes [#379](https://github.com/luisfabib/fhircraft/issues/379))
* Enforced `fhir_release` in the FHIR mapping parser and engine to initialize a release-bound mapping parser and engine ([#399](https://github.com/luisfabib/fhircraft/pull/399))


### Fixed 

* Updated `ToQuantity` and `ConvertsToQuantity` to now accept an optional unit parameter, allowing conversion to a specified unit and handling unit compatibility ([#355](https://github.com/luisfabib/fhircraft/pull/355), fixes [#310](https://github.com/luisfabib/fhircraft/issues/310))
* Added `clean_unit_string` and `convert_to` methods to the `Quantity` class to standardize and convert units, improving compatibility with the Pint library and UCUM unit conventions ([#355](https://github.com/luisfabib/fhircraft/pull/355))
* Fixed XML serialization structure in `FHIRBaseModel` to produce well-formed and standards-compliant output ([#356](https://github.com/luisfabib/fhircraft/pull/356), fixes [#319](https://github.com/luisfabib/fhircraft/issues/319))
* Updated the root node resource list in the FHIRPath lexer to be generated dynamically by querying the registry for all resource names across FHIR releases R4, R4B, and R5, instead of using a static hardcoded list ([#353](https://github.com/luisfabib/fhircraft/pull/353), fixes [#314](https://github.com/luisfabib/fhircraft/issues/314))
* Updated the FHIR mapping engine to catch `StructureDefinitionNotFoundError` in addition to `KeyError`, `ValueError`, and `AttributeError`, ensuring that failures to resolve structure definitions fall back gracefully to `ArbitraryModel` and log a warning, and to continue processing other structures even if one fails to resolve, instead of returning early ([#354](https://github.com/luisfabib/fhircraft/pull/354), fixes [#315](https://github.com/luisfabib/fhircraft/pull/315))
* Updated the PyPI classifiers to ensure all OSs are listed as supported and  to mark the project as a beta ([#391](https://github.com/luisfabib/fhircraft/pull/391), fixes [#371](https://github.com/luisfabib/fhircraft/issues/371), towards [#377](https://github.com/luisfabib/fhircraft/pull/377))
* Updated the package module to properly expose the `__version__` attribute and the build metadata to use a dynamic version sourced from the package itself ([#391](https://github.com/luisfabib/fhircraft/pull/391), fixes [#365](https://github.com/luisfabib/fhircraft/issues/365))
* Removed the vestigial CLI extra dependency from the project metadata ([#391](https://github.com/luisfabib/fhircraft/pull/391), fixes [#378](https://github.com/luisfabib/fhircraft/issues/378))
* Fixed an error rising only in Python 3.13 related to a type-hint causing errors at import-time ([#391](https://github.com/luisfabib/fhircraft/pull/391))
* Added explicit dependency pins for `pydantic_core` `typing_extensions` ([#392](https://github.com/luisfabib/fhircraft/pull/392), fixes [#362](https://github.com/luisfabib/fhircraft/issues/362))
* Fixed the FHIRPath `resolve()` function so that non-reference items in the collection are ignored (skipped) instead of causing an exception to be raised ([#394](https://github.com/luisfabib/fhircraft/pull/394), fixes [#307](https://github.com/luisfabib/fhircraft/issues/307))
* Fixed dead-code exception re-raise in package loading where `PackageNotFoundError` and `PackageResolutionError` were caught after a catch-all `Exception` handler and never propagated correctly ([#398](https://github.com/luisfabib/fhircraft/pull/398))
* Fixed a `re` module deprecation warning in the code generator ([#398](https://github.com/luisfabib/fhircraft/pull/398))
* Fixed `_resolve_mapping()` in `FHIRStructureMapper` to use `get_fhir_type()` for release-aware `StructureMap` resolution instead of hardcoded R5 types, enabling consistent R4, R4B, and R5 support. ([#398](https://github.com/luisfabib/fhircraft/pull/398), fixes [#373](https://github.com/luisfabib/fhircraft/issues/373))
* Updated the root node resource list in the FHIRPath lexer to be generated dynamically by querying the registry for all resource names across FHIR releases R4, R4B, and R5, instead of using a static hardcoded list ([#353](https://github.com/luisfabib/fhircraft/pull/353), fixes [#314](https://github.com/luisfabib/fhircraft/issues/314))
* Added `cache_limit` parameter to `FHIRPathParser.__init__()` (default: `1000`) to configure the maximum number of cached expressions per instance ([#400](https://github.com/luisfabib/fhircraft/pull/400), fixes [#397](https://github.com/luisfabib/fhircraft/issues/397))
* Updated the `FHIRBaseModel` methods`model_validate` and `model_validate_json` to raise a `TypeError` if `by_alias`, `extra`, or `by_name` are provided, instead of issuing warnings ([#402](https://github.com/luisfabib/fhircraft/pull/402), fixes [#385](https://github.com/luisfabib/fhircraft/issues/385))
* Fixed version range overlap in `get_FHIR_release_from_version` between R4B and R5 for release 4.2.0 ([#405](https://github.com/luisfabib/fhircraft/pull/405), fixes [#361](https://github.com/luisfabib/fhircraft/issues/361))
* Fixed pattern validation incorrectly applying dict-subset matching to non-dict scalar patterns in `validate_FHIR_element_pattern`, causing false validation failures when a pattern was a plain value rather than a structured object ([#409](https://github.com/luisfabib/fhircraft/pull/409))
* Renamed with a prepended underscore all internal primitive type submodules to ensure type checkers recognize primitive type aliase objects as such and not as modules ([#423](https://github.com/luisfabib/fhircraft/pull/423), fixes [#422](https://github.com/luisfabib/fhircraft/issues/422))
* Ensured all resource types accessible directly on the corresponding release module namespace by including a wildcard import of all core submodule resources ([#424](https://github.com/luisfabib/fhircraft/pull/424))
* Ensured that primitive type aliases (`fhir.string`, `fhir.date_`, etc) are used in generated factory models instead of the bare primitive type models (`fhir.String`, `fhir.Date`, etc.) to maintain flexibility in generated models ([#426](https://github.com/luisfabib/fhircraft/pull/426), fixes [#425](https://github.com/luisfabib/fhircraft/issues/425))
 
### Removed
* Removed unused methods and intermediate classes related to FHIRBaseModel ([#357](https://github.com/luisfabib/fhircraft/pull/357))
* Deleted vestigial documentation assets no longer used ([#389](https://github.com/luisfabib/fhircraft/pull/389))
* Removed all per-component exception modules (`fhir/path/exceptions.py`, `fhir/mapper/engine/exceptions.py`, etc.) ([#393](https://github.com/luisfabib/fhircraft/pull/393))
* Removed multiple objects (e.g. `FHIRMapper`, `FHIRPath`, `FHIRPathCollection`, `FhirPathParser`,etc.) from the public Fhircraft namespace ([#398](https://github.com/luisfabib/fhircraft/pull/398))
* Removed `mkdocs.yml` and all MkDocs Material configuration ([#403](https://github.com/luisfabib/fhircraft/pull/403))


----------------- 

## v0.8.3 - 2026-04-15

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.8.3) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.8.2...0.8.3)


### Fixed

* Fixed `validate_type_choice_element` to correctly handle FHIR primitive wrapper types by checking for instances of `FHIRPrimitiveModel` and using their `.value` attribute, solving false errors during model validation ([#351](https://github.com/luisfabib/fhircraft/pull/351))


----------------- 

## v0.8.2 - 2026-04-15

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.8.2) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.8.1...0.8.2)


### Fixed
- Fixed construction of resources where resolution could miss inherited type information or slicing metadata when an intermediate definition had no complete snapshot ([#347](https://github.com/luisfabib/fhircraft/pull/347))
- Fixed missing propagation of constrained children (including extension slicing use cases) for type-choice values in generated models ([#348](https://github.com/luisfabib/fhircraft/pull/348))
- Fixed model assembly path for profiles that constrain children on typed type-choice branches ([#348](https://github.com/luisfabib/fhircraft/pull/348))
- Fixed the FHIRPath `getValue()` fucntion to correctly unwrap the `value` attribute from FHIR primitive objects before returning, ensuring the function returns the actual primitive value rather than the wrapper object ([#349](https://github.com/luisfabib/fhircraft/pull/349))

----------------- 

## v0.8.1 - 2026-04-15

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.8.1) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.8.0...0.8.1)

### Fixed

- Ensured that elements (e.g. `Extension.url`) defined with FHIRPath-typed elements (which should not have extensions or ids) are not built using the new primitive classes (that can hold extensions and ids) but rather using Python native types ([#342](https://github.com/luisfabib/fhircraft/pull/342))
- Ensured generated FHIR resource models use lowercase primitive type aliases prefixed with a `fhir` module alias (e.g. `fhir.string`, `fhir.integer`) instead of importing and referencing the primitive classes directly (e.g. `String`, `Integer`)  ([#343](https://github.com/luisfabib/fhircraft/pull/343))
- Ensured primitive type-alias coercion correctly handles primitive model instances (including compatible parent primitive instances), so alias validation behaves consistently for both native Python inputs and class-based primitive values.  ([#344](https://github.com/luisfabib/fhircraft/pull/344), fixed [#341](https://github.com/luisfabib/fhircraft/pull/341))
- Added a `pyright: reportIncompatibleVariableOverride=false` directive at the top of the generated source code to disable incompatible variable override warnings from Pyright that are commonly raised in v0.8.0 due to narrowing of type annotations in FHIR model elements (a limitation of Python's type system, but compatible with Pydantic) ([#345](https://github.com/luisfabib/fhircraft/pull/345))
  
----------------- 

## v0.8.0 - 2026-04-12

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.8.0) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.7.1...0.8.0)

### Added

- Introduced class-based FHIR primitive type implementations (`String`, `Boolean`, `Integer`, `Decimal`, `Date`, `DateTime`, `Instant`, `Time`, `Code`, `Uri`, `Url`, `Canonical`, `Base64Binary`, `Oid`, `Id`, `Markdown`, `Uuid`, `Xhtml`, `PositiveInt`, `UnsignedInt`, and `Integer64` for R5) as dedicated modules under versioned `primitive/` packages for R4, R4B, and R5.
- Added a new base model `FHIRPrimitiveModel` to support operations and subclasssing of primitive classes.
- Added support for serializing and deserializing FHIR primitive placeholder fields (e.g. `_fieldName` extension containers) in the resource base model.
- Added `DefinitionIndex` exclusion of slice child nodes from path queries to avoid false positives in element lookups.

### Changed

- Replaced `TypeAliasType`-based primitive definitions in `TypeRegistry` and the old `datatypes/primitives.py` module with the new class-based primitive implementations ([#339](https://github.com/luisfabib/fhircraft/pull/339))
- Updated all built-in models to use the new primitive definitions and removed all old placeholder elements (`{fieldname}_ext`) throughout ([#339](https://github.com/luisfabib/fhircraft/pull/339))
- Updated the model factory to no longer create primitive extension placeholder elements and to resolve the new primitive types ([#339](https://github.com/luisfabib/fhircraft/pull/339))
- Updated the FHIRPath engine (string functions, math operations, type conversions, equality, boolean logic, and literals) to operate correctly on `FHIRPrimitive` model instances rather than raw Python scalars ([#339](https://github.com/luisfabib/fhircraft/pull/339))
- Updated the FHIR mapper engine (transforms, parser, rules, and source/target handlers) to consume the new primitive type classes ([#339](https://github.com/luisfabib/fhircraft/pull/339))
- Updated type utility functions to use the new primitive classes throughout ([#339](https://github.com/luisfabib/fhircraft/pull/339))
- Updated the documentation to reflect the class-based primitive model and shadow-field serialization behaviour ([#339](https://github.com/luisfabib/fhircraft/pull/339))

### Fixed

- Fixed `SnapshotResolver` to remove an unnecessary complex-type guard, allowing primitive type nodes to be constructed during snapshot resolution, fixing construction of resources with primitive-type extensions. ([#339](https://github.com/luisfabib/fhircraft/pull/339), fixes [#336](https://github.com/luisfabib/fhircraft/pull/336))

### Removed

- Removed the `fhircraft.fhir.resources.datatypes.primitives` module (replaced by per-version, per-type class modules) ([#339](https://github.com/luisfabib/fhircraft/pull/339))

----------------- 

## v0.7.1 - 2026-03-28

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.7.1) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.7.0...0.7.1)

### Added

- Added `skip_invalid` parameter to `StructureDefinitionRegistry.download_package` and `FHIRModelFactory.register_package` to gracefully skip `StructureDefinition` resources that fail validation, issuing a warning instead of raising an error ([#327](https://github.com/luisfabib/fhircraft/pull/327))
- Added `include_dependencies` parameter to `StructureDefinitionRegistry.download_package` and `FHIRModelFactory.register_package` to control whether package dependencies are automatically downloaded and registered alongside the requested package ([#327](https://github.com/luisfabib/fhircraft/pull/327))

### Fixed

- Fixed `toDate()`/`convertsToDate()`, `toDateTime()` / `convertsToDateTime()`, and `toTime()` / `convertsToTime()` to support `date`, `datetime`, `time`, `System.Date`, `System.DateTime`, and `System.Time` types rather than returning empty lists ([#320](https://github.com/luisfabib/fhircraft/pull/320), fixes [#328](https://github.com/luisfabib/fhircraft/pull/328))
- Updated the regular expression in `toDecimal` and `convertsToDecimal` to correctly recognize numbers with a leading plus sign, enabling support for strings like "+14" and "+14.5" in conversion functions ([#321](https://github.com/luisfabib/fhircraft/pull/321), fixes [#309](https://github.com/luisfabib/fhircraft/pull/309))
- Ensured that the FHIRPath `now()` function always returns a time-zone aware `DateTime` (fixed to the UTC offset) as required by the FHIRPath specification ([#322](https://github.com/luisfabib/fhircraft/pull/322), fixes [#312](https://github.com/luisfabib/fhircraft/pull/312))
- Fixed the propagation of any UTC offset from timezone-aware Python `datetime`/`time` objects into the FHIRPath `DateTime.hour_shift` / `DateTime.minute_shift` fields, preserving timezone information through serialization and comparison ([#322](https://github.com/luisfabib/fhircraft/pull/322))
- Fixed the FHIRPath `DateTime` / `Time` literals string parsing to ensure the `Z` suffix (UTC shorthand) is parsedas `hour_shift = 0` / `minute_shift = 0` ([#322](https://github.com/luisfabib/fhircraft/pull/322))
* Fixed spelling errors in the FHIRPath lexer calendar duration tokens list by replacing "miliseond" and "miliseconds" with the correct "millisecond" and "milliseconds" ([#323](https://github.com/luisfabib/fhircraft/pull/323), fixes [#313](https://github.com/luisfabib/fhircraft/pull/313))
- Introduced`TypePrecisionError` to signal that a comparison cannot be performed between FHIRPath values with different levels of precision, allowing equality operators to propagate an empty collection per the FHIRPath spec ([#324](https://github.com/luisfabib/fhircraft/pull/324))
- Refactored FHIRPath `Time` and `DateTime` literals to store seconds as `float` (combining seconds and milliseconds) instead of separate `second` and `millisecond` integer fields, improving sub-second precision handling ([#324](https://github.com/luisfabib/fhircraft/pull/324))
- Fixed `to_time()` and `to_datetime()` conversion methods to propagate timezone offset (`hour_shift` / `minute_shift`) into the returned Python `time`/`datetime` objects. ([#324](https://github.com/luisfabib/fhircraft/pull/324))
- Fixed `Time` and `DateTime` literals string parsers to accept 1–3 digit millisecond values and correctly combine them with the seconds field as a float ([#324](https://github.com/luisfabib/fhircraft/pull/324))
- Fixed `NotEquals` (`!=`) operator to return an empty collection when the operands are empty or of incompatible types, instead of incorrectly inverting a non-boolean result ([#324](https://github.com/luisfabib/fhircraft/pull/324), fixes [#305](https://github.com/luisfabib/fhircraft/pull/305))
- Fixed `Equivalent` (`~`) string comparison to normalize internal whitespace (collapsing runs of whitespace to a single space) in addition to trimming and lowercasing. ([#324](https://github.com/luisfabib/fhircraft/pull/324), fixes [#311](https://github.com/luisfabib/fhircraft/pull/311))
- Fixed `Equals` (`=`) and `Equivalent` (`~`) to return an empty collection when a `TypePrecisionError` is raised during comparison of values with differing precision levels ([#324](https://github.com/luisfabib/fhircraft/pull/324))
- Refactored `All.evaluate()` to use `.single()` for criteria evaluation so
  that single-item results are correctly unwrapped ([#324](https://github.com/luisfabib/fhircraft/pull/324))
- Update `validate_FHIR_element_pattern()` to use `is_dict_subset(_pattern, _element)` instead of `merge_dicts(_element, _pattern) == _element` to ensure that pattern containment is properly executed ([#325](https://github.com/luisfabib/fhircraft/pull/325), fixes [#317](https://github.com/luisfabib/fhircraft/pull/317))
- Ensured that extension placeholder fields for primitive type-choice variants (e.g. `value[x]`) are now named after the concrete typed field (`valueString_ext`, `valueBoolean_ext`, …) rather than the polymorphic base name (`value_ext`) ([#330](https://github.com/luisfabib/fhircraft/pull/330), fixes [#329](https://github.com/luisfabib/fhircraft/pull/329))
- Fixed factory to preserve base-type cardinality through differential merging such that profiled models no longer silently change array-fields into singleton ones ([#337](https://github.com/luisfabib/fhircraft/pull/337), fixes [#331](https://github.com/luisfabib/fhircraft/pull/331))
- Prevented `SlicedFieldBuilder` from emitting a redundant serialization alias when the field name was not renamed ([#337](https://github.com/luisfabib/fhircraft/pull/337), fixes [#332](https://github.com/luisfabib/fhircraft/pull/332))
- Fixed backbone field builder to short-circuit `build()` and return the original specific backbone type directly when the differential has no children, instead of generating an empty subclass ([#337](https://github.com/luisfabib/fhircraft/pull/337), fixes [#333](https://github.com/luisfabib/fhircraft/pull/333))
- Fixed `SnapshotResolver` to correctly resolve all base elements when an intermediate profile in the `baseDefinition` chain has no snapshot ([#337](https://github.com/luisfabib/fhircraft/pull/337), fixes [#334](https://github.com/luisfabib/fhircraft/pull/334))
- Ensured that extensions on complex type fields are correctly accounted for and generated by the model factory ([#337](https://github.com/luisfabib/fhircraft/pull/337), fixes [#335](https://github.com/luisfabib/fhircraft/pull/335))
- Implemented handling of prohibited fields (`0..0`) to be set as `None`-typed fields in the builder ([#337](https://github.com/luisfabib/fhircraft/pull/337))
- Updated `ElementNode.documentation` retrieval to skip non-alphanumeric-only content in the `short`, `definition` and `comment` ([#337](https://github.com/luisfabib/fhircraft/pull/337))
- Fixed `max_cardinality` type annotation to allow `None` in generated source code ([#337](https://github.com/luisfabib/fhircraft/pull/337))
- Ensured that multiple type codes on an element definition are supported in the factory resolver ([#337](https://github.com/luisfabib/fhircraft/pull/337))

----------------- 

## v0.7.0 - 2026-03-20

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.7.0) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.6.5...0.7.0)

### Added

-  Implemented a new modular factory architecture ([#296](https://github.com/luisfabib/fhircraft/pull/296))
     * Added a new `factory` package with dedicated sub-modules: `element_node`, `index`, `resolver`, `context`, `assembler`, `core`, and `exceptions` replacing the previous monolithic `factory.py`.
     * Added Specialised field builders `BaseFieldBuilder`, `SimpleFieldBuilder`, `BackboneFieldBuilder`, `SlicedFieldBuilder`, and `TypeChoiceFieldBuilder`, each responsible for compiling field information for a specific class of FHIR element.
     * Implemented a new `StructureDefinitionRegistry` dedicated registry for loading, storing, and resolving FHIR `StructureDefinition` resources, including dependency resolution via FHIR packages.
     * Cleaned and streamlined the public API for `FHIRModelFactory` for long-term stability  
        - Renamed `construct_resource_model` to `build`
        - Renamed `load_package` to `register_package`
        - Renamed `add_structure_definition` to `register`
        - Renamed `clear_cache` to `reset_cache`
        - Added new methods `get_registered_definition`, `has_registered_definition`, `unregister`, `list_registered_definitions`, `rebuild`, `is_built`, `list_built`, `evict`

- Implemented a `FHIRTypeRegistry` centralised registry for resolving FHIR type names and canonical URLs across all FHIR releases (R4, R4B, R5) ([#296](https://github.com/luisfabib/fhircraft/pull/296))
- Added support for to correctly handle slicing rules, particularly `closed` slicing ([#296](https://github.com/luisfabib/fhircraft/pull/296))
- Introduced FHIRPath expression parse caching so that identical expressions (common for FHIR invariant constraints) are compiled by PLY only once per process lifetime rather than on every constraint evaluation significantly reducing computation times ([#299](https://github.com/luisfabib/fhircraft/pull/299))
 Added a `StructureMapRegistry` that operates offline by default. StructureMaps must be registered before execution; the engine raises a clear error if an imported URL is not found. An optional internet fallback can be enabled to resolve canonical URLs at runtime ([#300](https://github.com/luisfabib/fhircraft/pull/300))
- Added support for the `import` clause: the engine now resolves canonical URLs declared in a StructureMap's `import` section, making groups defined in those maps available during execution. Wildcard URLs (e.g. `http://example.org/maps/*`) are supported and matched against all registered maps ([#300](https://github.com/luisfabib/fhircraft/pull/300), fixes [#37](https://github.com/luisfabib/fhircraft/pull/37))
- Added support for the `extends` clause, including: multi-level inheritance chains and cross-map inheritance ([#300](https://github.com/luisfabib/fhircraft/pull/300), fixes [#33](https://github.com/luisfabib/fhircraft/pull/33))
- Added a specific FHIR Mapping Language parser error message for the common scenario when a rule was not closed with a semicolon, providing a clear hint ([#302](https://github.com/luisfabib/fhircraft/pull/302))
- Added support the FHIRPath `System` type namespace ([#303](https://github.com/luisfabib/fhircraft/pull/303))

### Changed

- Consolidated the FHIR type utilities; all type lookups now go through a single `get_fhir_type` function backed by `FHIRTypeRegistry` ([#296](https://github.com/luisfabib/fhircraft/pull/296))
- Set the `ElementDefinition.id` field set as a `String` primitive rather than an `Id` primitive to avoid the inconsistency between the `Id` primitive regex constraints and the functional meaning for the `ElementDefinition` (namely the use of colon `:`) ([#296](https://github.com/luisfabib/fhircraft/pull/296))
- The resource factory no longer injects `meta.profile` with default values into constructed models ([#296](https://github.com/luisfabib/fhircraft/pull/296))
- - Renamed several of the configuration parameters for clarity and precision ([#298](https://github.com/luisfabib/fhircraft/pull/298))
    - Renamed `disable_warnings` to `disable_validation_warnings`
    - Renamed `disable_warning_severity` to `disable_fhir_warnings`
    - Renamed `disable_errors` to `disable_fhir_errors`
    - Renamed `disabled_constraints` to `disabled_fhir_constraints`
- Renamed `with_config()` context manager to `override_config()` for clarity and consistency ([#298](https://github.com/luisfabib/fhircraft/pull/298))
- Froze `FhircraftConfig` to raise an error upon direct attribute mutation ([#298](https://github.com/luisfabib/fhircraft/pull/298))
- Extended all constraint, pattern, fixed-value, type-choice, and cardinality validators to respect configuration `mode = 'skip'` by returning immediately ([#299](https://github.com/luisfabib/fhircraft/pull/299))
- Extended all assert-based validators (pattern, fixed-value, type-choice, cardinality) to respect configuration `mode = 'lenient'` by issuing warnings instead of raising errors, consistent with how FHIRPath constraint validators already behaved ([#299](https://github.com/luisfabib/fhircraft/pull/299))
- Switched resource context computation in FHIR models and lists to be lazy, deferring work until the context is actually accessed rather than computing it at construction time ([#299](https://github.com/luisfabib/fhircraft/pull/299))
- Renamed the `repository` attribute on `FHIRMappingEngine` to `structure_definition_registry` to better reflect its purpose and distinguish it from the new `structure_map_registry` ([#300](https://github.com/luisfabib/fhircraft/pull/300))
- Introduced `FHIRStructureMapper` as the new public interface for the FHIR Mapping Language. The old `FHIRMapper` is replaced by `FHIRStructureMapper` ([#318](https://github.com/luisfabib/fhircraft/pull/318))

### Fixed

- Enhanced the factory builder type resolver to detect elements with primitive FHIRPath-types and, consequently, to not generate extension placeholder elements (`*_ext`) and to use the `structuredefiniton-fhir-type` to determine the proper FHIR-native primitive type to use. ([#296](https://github.com/luisfabib/fhircraft/pull/296), fixes [#290](https://github.com/luisfabib/fhircraft/pull/290))
- Removed primitive extension placeholder elements from built-in model fields with FHIRPath types (`Element.id_ext`, `Extension.url_ext`, `Xhtml.value_ext`, and all downstream models) and updated their type of `Extension.url` (`String` to `Uri`) and of `Element.id` (`String` to `Id`) across all releases (R4, R4B , R5) ([#296](https://github.com/luisfabib/fhircraft/pull/296), fixes [#288](https://github.com/luisfabib/fhircraft/pull/288))
- Ensured that sliced field type unions and their referenced slice models use concrete base element types  (e.g. `ObservationComponent`) rather than base types (e.g. `BackboneElement`) when constructing sliced elements in differential mode ([#296](https://github.com/luisfabib/fhircraft/pull/296), fixes [#292](https://github.com/luisfabib/fhircraft/pull/292) and [#293](https://github.com/luisfabib/fhircraft/pull/293))
- Fixed sliced field construction to correctly inherit slices already defined on the parent model's field when constructing sliced in differential mode ([#296](https://github.com/luisfabib/fhircraft/pull/296), fixes [#294](https://github.com/luisfabib/fhircraft/pull/294))
- Fixed multiple issues related to differential resolution including ([#296](https://github.com/luisfabib/fhircraft/pull/296))
     * Ensured that intermediate-node path lookups not defined in the differential are accounted.
     * Fixed the resolution so that a differential is always resolved agains a snapshot and not against a partially resolved differential.
     * Enabled support for recursive resolution against a sequence of base definitions. 
- Fixed `Dosage.doseAndRate`  (R4, R4B, R5) polymorphic fields (`doseQuantity`, `rateQuantity`) to now correctly reference `Quantity` instead of `SimpleQuantity` in the validator and correctly validate values ([#296](https://github.com/luisfabib/fhircraft/pull/296))
- Fixed the `validate_slicing_cardinalities` validator to correctly handle `None` values in the `max` cardinality ([#296](https://github.com/luisfabib/fhircraft/pull/296))
- Updated the slice cardinality validator to only validate cardinalities when at least one slice instance is present, consistent with how element cardinalities are handled and avoiding false violations when a discriminator cannot be evaluated (e.g. value-set binding slices) ([#296](https://github.com/luisfabib/fhircraft/pull/296), fixes [#295](https://github.com/luisfabib/fhircraft/pull/295))
- Replaced `**kwargs` in `configure()` and `override_config()` with explicit keyword-only typed parameters; unrecognized arguments now raise `TypeError` at call time ([#298](https://github.com/luisfabib/fhircraft/pull/298), fixes [#208](https://github.com/luisfabib/fhircraft/pull/208))
- Fixed parser to allow declarations in any order within FHIR Mapping Language scripts, rather than requiring a strict fixed sequence. ([#302](https://github.com/luisfabib/fhircraft/pull/302), fixes [#301](https://github.com/luisfabib/fhircraft/pull/301)).
- Updated the parser to raise `FhirMappingLanguageParserError` when the `map` statement appears more than once in a single script ([#302](https://github.com/luisfabib/fhircraft/pull/302))


### Removed

- Replaced the monolithic `factory.py` (2,200+ lines) by the new `factory/` package ([#296](https://github.com/luisfabib/fhircraft/pull/296))
- Replaced the `StructureDefinitionRepository` module and its associated tests, now superseded by `StructureDefinitionRegistry` ([#296](https://github.com/luisfabib/fhircraft/pull/296))
- Removed `ValidationConfig` dataclass and merged its fields directly into `FhircraftConfig` ([#298](https://github.com/luisfabib/fhircraft/pull/298))

----------------- 

## v0.6.5 - 2026-02-26

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.6.5) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.6.4...0.6.5)

### Added

- Added an "AI Tools and Human Attribution" info box to the contributing guidelines, outlining acceptable and unacceptable types of AI-assisted contributions, and emphasizing the requirement for human review and responsibility ([#286](https://github.com/luisfabib/fhircraft/pull/286))
- Implemented a manifest-based FHIR resource `StructureDefinition` lookup system for factory model construction based on canonical URL and name for performance and stability ([#281](https://github.com/luisfabib/fhircraft/pull/281))

### Changed

- Splited the `definitions/R{x}/profiles-resources.json` and `definitions/R{x}/profiles-types.json` files into individual files containing just the bundled `StructureDefinition` resources, largely decreasing the overall package size ([#281](https://github.com/luisfabib/fhircraft/pull/281))

### Fixed

- Added support for the logic that allows correctly creating models for slices of primitive types with extension placeholders, improving compatibility with FHIR extension patterns ([#276](https://github.com/luisfabib/fhircraft/pull/276))
- Fixed errors in factory methods when trying to load structure definitions of complex-type resources ([#281](https://github.com/luisfabib/fhircraft/pull/281))
- Fixed the differential element merging to recursively merge parent elements in the element path hierarchy. This ensures all intervening elements are created and properly merged with base definitions ([#278](https://github.com/luisfabib/fhircraft/pull/278), fixes [#279](https://github.com/luisfabib/fhircraft/pull/279))
- Fixed an issue with the differential merging to ensure that it succeeds even if the base definition has a different base name as the derived resource ([#278](https://github.com/luisfabib/fhircraft/pull/278))
- Ensured that when constructing differential mode profiles, specialized BackboneElement subclasses from the base model are used as bases instead of generic BackboneElement, allowing proper inheritance of backbone element structure ([#283](https://github.com/luisfabib/fhircraft/pull/283), fixes [#277](https://github.com/luisfabib/fhircraft/pull/277))
- Prevented identical inherited properties from being in generated source code of derived classes, while still generating properties that are new or have different implementations ([#285](https://github.com/luisfabib/fhircraft/pull/285))

----------------- 

## v0.6.4 - 2026-02-20

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.6.4) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.6.3...0.6.4)

### Fixed


- Ensured that profiled complex types with pattern or fixed values result in the correct default type when set ([#269](https://github.com/luisfabib/fhircraft/pull/269), fixes [#111](https://github.com/luisfabib/fhircraft/pull/111)) 
- Sanitized StructureDefinition.name values to ensure valid Python class identifiers ([#269](https://github.com/luisfabib/fhircraft/pull/269), fixes [#264](https://github.com/luisfabib/fhircraft/pull/264)) 
- Fixed cardinality resolution to fall back to base model when not resolved in structure definition ([#269](https://github.com/luisfabib/fhircraft/pull/269))
- Fixed the construction of slice models by passing the correct base class for constructing its element fields ([#269](https://github.com/luisfabib/fhircraft/pull/269))
- Changed the representation of fixed-value constraints from `Enum` and `Literal` to proper Pydantic field validators to ensure correct functionality even for complex values ([#269](https://github.com/luisfabib/fhircraft/pull/269), fixes [#263](https://github.com/luisfabib/fhircraft/pull/263)) 
-  Enabled polymorphic deserialization for profile models to accept instances of their parent classes, matching the behavior of dictionary deserialization. Profile fields now properly validate and adopt parent class instances while preserving all data ([#270](https://github.com/luisfabib/fhircraft/pull/270), fixes [#262](https://github.com/luisfabib/fhircraft/pull/262))
-  Ensured FHIR Pydantic fields are always nullable independently of default value ([#269](https://github.com/luisfabib/fhircraft/pull/269))
- Updated the model source code generation logic and template ([#272](https://github.com/luisfabib/fhircraft/pull/272), [#271](https://github.com/luisfabib/fhircraft/pull/271))
   * Removed hardcoded import statements in favor of dynamically generated imports, ensuring that only the required modules and objects are imported for each generated resource ([#272](https://github.com/luisfabib/fhircraft/pull/272), fixes [#261](https://github.com/luisfabib/fhircraft/pull/261))
   * Removed the `model_rebuild()` calls to avoid unnecessary model rebuilds ([#271](https://github.com/luisfabib/fhircraft/pull/271), fixes [#261](https://github.com/luisfabib/fhircraft/pull/267))
   * Avoided setting field descriptions when explicitly set as `None` or empty strings ([#269](https://github.com/luisfabib/fhircraft/pull/269))
- Prevented the resource factory of creating empty slice models if there are no fields and no validators specified for the slice ([#273](https://github.com/luisfabib/fhircraft/pull/273), fixes [#265](https://github.com/luisfabib/fhircraft/pull/265))

----------------- 

## v0.6.3 - 2026-02-13

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.6.3) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.6.2...0.6.3)

### Fixed

- Improve code generator to reduce boilerplate and repetitive code in auto-generated model definitions source code ([#256](https://github.com/luisfabib/fhircraft/pull/256))
  * Updated the code generator to serialize and include non-built-in bases in generated code, enabling proper handling of custom base classes
  * Fixed the factory method for differential elements resolution to ensure properties such as constraints are not reintroduced if not specified by the differential definition
  * Fixed the code generator to also check in ancestor bases of the requested models for inherited validators
  * Prevented unnecessary class variable definitions from being inherited from parent classes to avoid duplicate
- Resolve bug in factory when dealing with differentials that slice an element within a complex or backbone type. When profiling `Observation.code.coding:slice`, the slice cannot be resolved against the base because `Observation.code.coding` is implicitly derived from `Observation.code`'s type rather than explicitly defined in the snapshot. This causes the sliced element to lose type information and be omitted from code generation ([#257](https://github.com/luisfabib/fhircraft/pull/257), fixes [#255](https://github.com/luisfabib/fhircraft/pull/255))
- Ensured that when merging the differential element definitions, if the sliced element's ID is present in the base snapshot, then it is resolved against it with fallback to resolution against the path ([#257](https://github.com/luisfabib/fhircraft/pull/257))
- Pattern and fixed-value constraints on slices are now enforced. When a slice definition includes pattern values such as `patternCodeableConcept`, the generated model will validate  slice instances against the specified pattern and include appropriate default values. ([#259](https://github.com/luisfabib/fhircraft/pull/259), fixes [#258](https://github.com/luisfabib/fhircraft/pull/258))
- Limited polymorphic deserialization to abstract FHIR resource classes (`_abstract=True`) to avoid pollution of deserialization of other classes after creating new resource models ([#258](https://github.com/luisfabib/fhircraft/pull/258))

----------------- 

## v0.6.2 - 2026-02-09

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.6.2) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.6.1...0.6.2)

### Added

- Added support to the FHIRPath `resolve()` function for resolution of internal references when the `%resource` environment variable is available ([#252](https://github.com/luisfabib/fhircraft/pull/252))
- Added support for implicit FHIRPath evaluation context to the `evaluate` transform during mapping ([#246](https://github.com/luisfabib/fhircraft/pull/246), fixes [#39](https://github.com/luisfabib/fhircraft/pull/39) and [#217](https://github.com/luisfabib/fhircraft/pull/217))
- Added support for implicit type casting to the `cast` transform during mapping ([#246](https://github.com/luisfabib/fhircraft/pull/246), fixes [#38](https://github.com/luisfabib/fhircraft/pull/38))
- Added support for implicit system detection to the `cp` transform during mapping ([#246](https://github.com/luisfabib/fhircraft/pull/246), fixes [#40](https://github.com/luisfabib/fhircraft/pull/40))



### Changed 

- Updated the FHIR Mapping Language parser to no longer strip quotes from FHIRPath expressions, ensuring that string FHIRPaths within the mappings (e.g. constants) retain their quotes during parsing ([#251](https://github.com/luisfabib/fhircraft/pull/251), fixes [#213](https://github.com/luisfabib/fhircraft/pull/213) and [#216](https://github.com/luisfabib/fhircraft/pull/216))
- Removed support to the FHIRPath `resolve()` function for attempting resolution of URL references using the reference as absolute URL for security reasons, now warning instead ([#252](https://github.com/luisfabib/fhircraft/pull/252))



### Fixed

- Fixed resolution of FHIRPaths within source context scopes for the `where` and `check` statements ([#246](https://github.com/luisfabib/fhircraft/pull/246), fixes [#215](https://github.com/luisfabib/fhircraft/pull/215))
- Fixed documentation mapping examples not returning the correct results ([#246](https://github.com/luisfabib/fhircraft/pull/246), fixes [#220](https://github.com/luisfabib/fhircraft/pull/220))
- Fixed transforms to allow variables to be passed as arguments ([#246](https://github.com/luisfabib/fhircraft/pull/246), fixes [#218](https://github.com/luisfabib/fhircraft/pull/218))
- Expanded the FHIR Mapper parser grammar to allow reserved words (e.g. `group`, `import`, `source`, etc.) to be used as identifiers both in mapping rules and its FHIRPath expressions ([#250](https://github.com/luisfabib/fhircraft/pull/250), fixes [#214](https://github.com/luisfabib/fhircraft/pull/214))
- Modified the FHIRPath `Literal` class so that the string represenations of date, datetime, and time values are represented with an `@` prefix (e.g., `@2014-01-01`), aligning with FHIRPath conventions ([#249](https://github.com/luisfabib/fhircraft/pull/249), fixes [#247](https://github.com/luisfabib/fhircraft/pull/247))
- Fixed the string representation of FHIRPath index invocations (e.g., `a[2]`), which was previously represented with a dot ([#249](https://github.com/luisfabib/fhircraft/pull/249), fixes [#248](https://github.com/luisfabib/fhircraft/pull/248))
- Ensured that `resource_url` cannot be evaluated to `None` within the FHIRPath `resolve()` function, which was leading to `AttributeError` ([#252](https://github.com/luisfabib/fhircraft/pull/252), fixes [#240](https://github.com/luisfabib/fhircraft/pull/240))
- Fixed XML serialization to wrap contained/nested resources in their respective resource type tags during XML serialization ([#253](https://github.com/luisfabib/fhircraft/pull/253), fixes [#219](https://github.com/luisfabib/fhircraft/pull/219))


----------------- 

## v0.6.1 - 2026-02-03

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.6.1) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.6.0...0.6.1)

### Added

- Implemented one official FHIR example file for each core FHIR resource and a corresponding unit test to validate core resource model compliance across R4, R4B, and R5 releases ([#244](https://github.com/luisfabib/fhircraft/pull/244))

### Changed 

- Removed redundant validator methods and duplicate field definitions that unnecessarily overrode their inherited counterparts from the base class ([#236](https://github.com/luisfabib/fhircraft/pull/236))


### Fixed

- Added missing aliases for fields containing reserved keywords (e.g. `class_`, `import_`,  etc.) in 15+ resources across R4, R4B, R5 ensuring correct (de)serialization ([#227](https://github.com/luisfabib/fhircraft/pull/227)) and ensured they are properly evaluated in FHIRPath ([#233](https://github.com/luisfabib/fhircraft/pull/233))
- Added missing `_type` metadata attribute to the R4 `CommunicationRequest` class ([#229](https://github.com/luisfabib/fhircraft/pull/229))
- Added validation to ensure the FHIRPath `iif()` function only operates on singleton collections, fixed criterion evaluation for empty input collections instead of iterating over collection items, and added type checking to ensure criterion evaluates to a boolean value ([#231](https://github.com/luisfabib/fhircraft/pull/231), fixes [#230](https://github.com/luisfabib/fhircraft/pull/230)) 
- Fixed FHIRPath comparison operators when comparing `Quantity` subclasses such as `Age`, `Duration`, etc. ([#232](https://github.com/luisfabib/fhircraft/pull/232), fixes [#226](https://github.com/luisfabib/fhircraft/pull/226)) 
- Updated the `ref-1` constraint validation logic to skip evaluation when `_root_resource` or `_resource` attributes are not set, preventing FHIRPath evaluation errors ([#234](https://github.com/luisfabib/fhircraft/pull/234))
- Changed the FHIRBaseModel context setup for complex types by ensuring `_resource` and `_root_resource` are only set for actual FHIR resources and children objects, not root complex datatypes ([#234](https://github.com/luisfabib/fhircraft/pull/234))
- Added the missing backbone elements for the elements of the R5 `Availability` class ([#236](https://github.com/luisfabib/fhircraft/pull/236))
Ensured that the `List` exposed in the `fhircraft.fhir.resourcres.datatypes.R5.core` module is the FHIR model and not `typing.List` ([#236](https://github.com/luisfabib/fhircraft/pull/236))
- Improved the FHIRPath `comparable()`, `lowBoundary()`, `highBoundary()`, `toQuantity()`, and `toString()` functions to work with `FHIR.Quantity` types and subclasses ([#238](https://github.com/luisfabib/fhircraft/pull/238))
- Fixed issue in FHIRPath `comparable()` function to return `False` when one of the input values evaluates to `None`, conforming with the FHIRPath specification for this function ([#239](https://github.com/luisfabib/fhircraft/pull/239))
- Fixed errors during validation due to `%resource` not being defined by moving all FHIR invariant constraint validators in classes inheriting from `BackboneElement` to their core resource parent class to ensure they evaluate within the context of the full resource ([#236](https://github.com/luisfabib/fhircraft/pull/236))
- ixed FHIRPath math operators (addition, subtraction, multiplication, division) to work with mixed FHIRPath and FHIR `Quantity` types and with quantities of different (compatible) units ([#238](https://github.com/luisfabib/fhircraft/pull/238))
- Fixed `toString()` conversion to properly extract unit from `FHIR.Quantity` objects ([#238](https://github.com/luisfabib/fhircraft/pull/238))
- Fixed handling of UCUM unit codes with special characters (square brackets, quotes, curly braces) to ensure that UCUM unit codes such as, e.g. `mm[Hg]`, `{fractions}`, or `[arb'Unit]` are properly processed by FHIRPath `Quantity` objects ([#238](https://github.com/luisfabib/fhircraft/pull/238))
- Added missing `manufactured_item_definition` and `nutrition_product` imports to the R4B core module ([#241](https://github.com/luisfabib/fhircraft/pull/241))
- Added missing `resourceType` field to the R4B `ExampleScenarioInstance` class ([#241](https://github.com/luisfabib/fhircraft/pull/241))
- Updated the initialization of `UnitRegistry` in FHIRPath `Quantity` literals to set `autoconvert_offset_to_baseunit=True`, ensuring offset units are automatically converted to their base units ([#243](https://github.com/luisfabib/fhircraft/pull/243), fixes [#242](https://github.com/luisfabib/fhircraft/pull/242))


----------------- 

## v0.6.0 - 2026-01-30

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.6.0) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.5.0...0.6.0)

### Added

- Added support for differential-based FHIR model construction allowing more efficient resource creation and modification ([#156](https://github.com/luisfabib/fhircraft/pull/156))
    * Established using the `StructureDefinition.differential` as default behavior for contructing FHIR resource models. 
    * Introduced `construction_mode` configuration to the resource factory with `SNAPSHOT`, `DIFFERENTIAL`, and `AUTO` modes to control how to build resource models from structure definitions
- Added support for XML (de)serialization of FHIR resources through the new methods `model_dump_xml` and `model_validate_xml` ([#154](https://github.com/luisfabib/fhircraft/pull/154))
- Added support for mapping arbitrary structures as sources in FHIR Mapping Language enabling more flexible data transformations without requiring a strict structure definition ([#153](https://github.com/luisfabib/fhircraft/pull/153))
- Added support for nested target elements in FHIR Mapping Language parser to detect nested target paths and recursively expand them into intermediate targets with generated variables and nested rules, following the FHIR specification ([#160](https://github.com/luisfabib/fhircraft/pull/160))
- Added suuport for identity transforms and default group mappings in the FHIR Mapping Language engine ([#165](https://github.com/luisfabib/fhircraft/pull/165), fixes [#164](https://github.com/luisfabib/fhircraft/issues/164))
  - Enhanced the mapping engine to track groups with `StructureMap.group.typeMode` of `types` or `type-and-types` and makes them available for automatic invocation when using default mapping rules.
  - Introduced an internal `_DefaultMappingGroup_` symbol both for the FML parser and mapping engine to denote a dynamic mapping group that resolves into an appropriate default mapping group based on type context, with fallback to a simple copy group.
- Overhauled the  documentation ([#184](https://github.com/luisfabib/fhircraft/pull/184))
  - Added new user guides with better storylines, clearer explanation, better examples and with references to external resources   
  - Restructured the technical API reference for better navigation and removed internal (private) API documentation
  - Added a new suite of tests that ensure that all documentation examples are error-free.
- Added `ElementDefinition` models missing for all FHIR releases (R4, R4B, R5) ([#189](https://github.com/luisfabib/fhircraft/pull/189))
- Missing nested backbone elements in `Dosage`, `Timing` and `DataRequirements` complex types across R4, R4B and R5 ([#224](https://github.com/luisfabib/fhircraft/pull/224))
- Added multi-release FHIR Support for mapping parser and engine ([#221](https://github.com/luisfabib/fhircraft/pull/221))
- Added new class variables to all `FHIRBaseModel` subclasses to contain FHIR metadata ([#212](https://github.com/luisfabib/fhircraft/pull/212))
  - Added `_abstract` to indicate concrete resource implementations
  - Added `_type` field containing the FHIR resource type name to replace the now removed Pydantic field `resourceType`
  - Added `_canonical_url` containing the official HL7 FHIR structure definition URL

### Changed

- All Pydantic FHIR models now forbid extra fields for enhanced validation and strict FHIR conformance ([#223](https://github.com/luisfabib/fhircraft/pull/223))
- Updated the FHIRPath and FHIR Mapping Language parsers and lexers to reduce overhead and wasteful instantiation greatly improving overall performance ([#155](https://github.com/luisfabib/fhircraft/pull/155))
- Updated the type choice validator `validate_type_choice_element` to also check for the absence of types not permitted by the structure definition ([#156](https://github.com/luisfabib/fhircraft/pull/156))
- Updated the FHIRPath mixin methods now include optional `environment` argument for custom environment variables ([#169](https://github.com/luisfabib/fhircraft/pull/169), fixes [#166](https://github.com/luisfabib/fhircraft/issues/166))
- Changed FHIR model fields validation to support both name (`validate_by_name`) and alias (`validate_by_alias`) validation ([#175](https://github.com/luisfabib/fhircraft/pull/175))
- Changed the FHIR Mapping Language comment handling to ignore comments rather than attempting to parse them as `StructureMap` documentation elements ([#182](https://github.com/luisfabib/fhircraft/pull/182))
  
- FHIR constraint validators refactored from field-level to model-level validation for proper environment access ([#201](https://github.com/luisfabib/fhircraft/pull/201))
- Added multiple checks to raise errors in the mapping engine if critical elements are not set in the `StructureMap` resource ([#188](https://github.com/luisfabib/fhircraft/pull/188))
- Refactored all FHIR element constraint validators from Pydantic's `@field_validator` decorator to `@model_validator(mode="after")` to ensure FHIRPath invariant constraint evaluated on fully built instances with access to environment variables ([#201](https://github.com/luisfabib/fhircraft/pull/201), fixes [#190](https://github.com/luisfabib/fhircraft/issues/190))
- Updated the repository and factory methods to now use version-specific models instead of a bootstrapped `StructureDefinition` and `ElementDefinition` model. Avoids lost version-specific data when version-specific fields that were ignored during validation or during round-trip validation ([#210](https://github.com/luisfabib/fhircraft/pull/210))


### Fixed

- Improved the behavior of the code generator for factory-generated models, nested annotations, and type alias serialization ([#156](https://github.com/luisfabib/fhircraft/pull/156), fixes [#138](https://github.com/luisfabib/fhircraft/issues/138))
- Updated the `GreaterThan`, `LessThan`, `LessEqualThan` and `GreaterEqualThan` FHIRPath operators to treat zero (`0`) as a valid value, preventing it from being skipped in comparisons ([#158](https://github.com/luisfabib/fhircraft/pull/158), fixes [#157](https://github.com/luisfabib/fhircraft/issues/157))
- Fixed the evaluation of the FHIRPath `All` operator to properly evaluate the boolean values returned by the criteria expressions ([#158](https://github.com/luisfabib/fhircraft/pull/158))
- Fixed `Extension` field types to use forward references to avoid import errors on runtime ([#159](https://github.com/luisfabib/fhircraft/pull/159))
- Fixed the FHIRPath equality operator string representation to use single equals sign (`=`) to fix errors encountered during mapping ([#163](https://github.com/luisfabib/fhircraft/pull/163), fixes [#161](https://github.com/luisfabib/fhircraft/issues/161) and [#162](https://github.com/luisfabib/fhircraft/issues/162))
- Updated the FHIRPath parser to support type specifiers containing resource names like `FHIR.Patient` ([#170](https://github.com/luisfabib/fhircraft/pull/170), fixes [#170](https://github.com/luisfabib/fhircraft/issues/170))
- Updated the FHIRPath engine to support arguments of type `FHIRPath` in functions already taking `Literal` type values allowing runtime evaluation of dynamic input arguments ([#172](https://github.com/luisfabib/fhircraft/pull/172), fixes [#171](https://github.com/luisfabib/fhircraft/issues/171))
- Fixed the FHIRPath lexer to correctly handle escaped quotes (`\'` and `\"`) in strings supporting escape sequences usch as regexes ([#181](https://github.com/luisfabib/fhircraft/pull/181), fixes [#181](https://github.com/luisfabib/fhircraft/issues/181))
- Improved the code generator's handling of `default_factory` values containing lambda-functions or `BaseModel` instances ([#183](https://github.com/luisfabib/fhircraft/pull/183), fixes [#180](https://github.com/luisfabib/fhircraft/issues/180))
- Fixed multiple bugs in the FHIR Mapping Language engine ([#188](https://github.com/luisfabib/fhircraft/pull/188))
  - Fixed a bug leading to resolvable structure types not being recognized and treating all targets as `ArbitraryModel` instances and returning dictionaries (Fixes [#187](https://github.com/luisfabib/fhircraft/issues/187))
  - Fixed structure definition resolution logic in mapping engine to use `StructureDefinition.name` as default alias when not specified
  - Fixed HTML validation issues in FHIR Mapping Language parser when setting `StructureMap.text` with HTML-escaping mapping content
- Fixed a `TypeError` in FHIRPath `Union` operation by removing unnecessary sorting that failed when collections contained incomparable types ([#196](https://github.com/luisfabib/fhircraft/pull/1196), fixes [#194](https://github.com/luisfabib/fhircraft/issues/194))
- Fixed the environment variable precedence issue where default FHIRPath variables (`%context`, `%resource`, `%rootResource`, `%fhirRelease`) were overriding user-provided environment variables in nested evaluations. Custom environment variables now properly take precedence over system defaults when both are present ([#197](https://github.com/luisfabib/fhircraft/pull/197), fixes [#193](https://github.com/luisfabib/fhircraft/issues/193))
- Resolved FHIRPath ambiguity issues where negative numbers conflicted with subtraction operators ([#198](https://github.com/luisfabib/fhircraft/pull/198), fixes [#198](https://github.com/luisfabib/fhircraft/issues/198))
- Replaced `type.code.contains(':')` with `type.select(code.contains(':')).exists()` for the official FHIR `eld-11` constraint validation expression in `ElementDefinition` class for R5 release to properly handle collections with multiple `type.code` values ([#199](https://github.com/luisfabib/fhircraft/pull/199), fixes [#195](https://github.com/luisfabib/fhircraft/issues/195))
- Fixed the incorrect resolution of the $this variable in FHIRPath expressions when used within nested function calls. Previously, $this would maintain the outer collection item context instead of updating to reflect the current evaluation context for certain FHIRPath functions ([#203](https://github.com/luisfabib/fhircraft/pull/203), fixes [#202](https://github.com/luisfabib/fhircraft/issues/202))
- Added missing placeholder `*_ext` fields for all primitive `Extension.value[x]` choices ([#206](https://github.com/luisfabib/fhircraft/pull/206), fixes [#205](https://github.com/luisfabib/fhircraft/issues/205))
- Fixed the model factory to now create placeholder elements for list-type elements with correct typing and update all model fields so primitive extension fields for list-type elements use `Optional[List[Optional[Element]]]` for FHIR compliance ([#207](https://github.com/luisfabib/fhircraft/pull/207), fixes [#204](https://github.com/luisfabib/fhircraft/issues/204))
- Ensured that the `%fhirRelease` FHIRPath environment variable is available when evaluating FHIR invariant constraints ([#212](https://github.com/luisfabib/fhircraft/pull/212))
- Enforced stronger validation and regex-patterns for string-representation of FHIR primitive types ([#222](https://github.com/luisfabib/fhircraft/pull/222))
  - Fixed primitive type string representations to avoid partial matches leading to wrong type assignments or checks
  - Fixed integer primitive types to reject out-of-range values for 32-bit signed integers (`Integer`, `PositiveInt`, `UnsignedInt`)
  - Fixed integer primitive types to reject out-of-range values for 64-bit signed integers (`Integer64`)
  - Enhanced the `Base64Binary` primitive type to validate proper base64 encoding and padding rule 
- Added missing nested backbone elements in `Dosage`, `Timing` and `DataRequirements` complex types accross R4, R4B and R5 leading to errors when evaluating their invariant constraints ([#224](https://github.com/luisfabib/fhircraft/pull/224))

### Removed  

- Bootstrapped  `StructureDefinition` and `ElementDefinition` models containing only fields common to all releases and without validation ([#210](https://github.com/luisfabib/fhircraft/pull/210))
- All resourceType fields from resource models that were redundant with new metadata system [#212](https://github.com/luisfabib/fhircraft/pull/212)
- Duplicate `domain_resource.py` and `resource.py` modules in the R4, R4B, and R5 complex-type modules [#212](https://github.com/luisfabib/fhircraft/pull/212)
  

----------------- 

## v0.5.0 - 2025-12-19

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.5.0) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.4.2...0.5.0)

### Added

* Added a new configuration module that provides thread-safe global and context-local configuration management, and exposes functions for configuring, resetting, and modifying validation settings. This includes context manager support and environment variable loading ([#150](https://github.com/luisfabib/fhircraft/pull/150)) 

* Added configuration parameters to control how validation of FHIR resource invariants is executed, including their severity, type of feedback, or completely skipping their validation. ([#150](https://github.com/luisfabib/fhircraft/pull/150)) 

### Changed 

* Changed the logging level from `info` to `debug` for log entries created by the FHIRPath `trace` function. ([#147](https://github.com/luisfabib/fhircraft/pull/147))  

### Fixed 

* Added the `packaging` module as a core dependency to avoid import errors if `pytest` is not installed in the executing environment. ([#149](https://github.com/luisfabib/fhircraft/pull/149), fixes [#148](https://github.com/luisfabib/fhircraft/pull/148)) 

* Updated import statements in core FHIR resource modules to alias `typing.List` as `ListType` where necessary to avoid overshadowing the FHIR `List` model. ([#151](https://github.com/luisfabib/fhircraft/pull/151), fixes [#139](https://github.com/luisfabib/fhircraft/pull/139)) 

## v0.4.2 - 2025-12-05

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.4.2) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.4.1...0.4.2)

### Changed

* Added thread-local stacks to track recursion during polymorphic serialization and deserialization, preventing infinite recursion in nested FHIR resource structures. This replaces the previous global flag approach for recursion protection. ([#142](https://github.com/luisfabib/fhircraft/pull/142))

### Fixed 

* Removed the `generic_FHIR_resource_validator` methods for the outcome, resource, and issues fields in the Bundle resource for R4, R4B, and R5. Since these were calling the previously removed `validate_contained_resource` an error was raised whenever evaluating a `Bundle` ([#140](https://github.com/luisfabib/fhircraft/pull/140))
* Modified `FHIRBaseModel._serialize_fhir_field_polymorphically` and `FHIRBaseModel._deserialize_polymorphically` to remove temporary disabling of polymorphic flags, relying instead on stack-based recursion protection. This ensures that nested resources are handled correctly and safely. ([#142](https://github.com/luisfabib/fhircraft/pull/142), fixes [#141](https://github.com/luisfabib/fhircraft/pull/141))


## v0.4.1 - 2025-12-03

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.4.1) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.4.0...0.4.1)

### Added

- Added internal `_fhir_release` attribute to `FHIRBaseModel` and initialized it to correct values in base resources across R4, R4B, and R5 for proper version tracking and context awareness ([#132](https://github.com/luisfabib/fhircraft/pull/132))
- Implemented new automated FHIRPath environment variable `%fhirRelease` that tracks the resource context's FHIR release version ([#132](https://github.com/luisfabib/fhircraft/pull/132))

### Changed

- Updated `TypeSpecifier` to support multiple FHIR releases with enhanced error handling and version-specific type resolution ([#132](https://github.com/luisfabib/fhircraft/pull/132))
- Enhanced FHIRPath mixin to automatically set `%fhirRelease` for better context-aware evaluation ([#132](https://github.com/luisfabib/fhircraft/pull/132))


### Fixed

- Fixed `DomainResource` invariant `dom-3` for all FHIR releases prior to R5 by replacing incorrect FHIRPath fragments `descendants().as()` with `descendants().ofType()` throughout ([#130](https://github.com/luisfabib/fhircraft/pull/130), fixes [#128](https://github.com/luisfabib/fhircraft/issues/128))
- Fixed polymorphic serialization check in `FHIRBaseModel` by adding type check to ensure polymorphic serialization is only attempted on instances of `FHIRBaseModel` ([#131](https://github.com/luisfabib/fhircraft/pull/131), fixes [#129](https://github.com/luisfabib/fhircraft/issues/129))
- Fixed FHIR `Reference` resource `ref-1` invariant validator to only evaluate its FHIRPath expression if the instance is assigned to a resource, allowing `Reference` objects with local references to be built outside of a root resource context ([#132](https://github.com/luisfabib/fhircraft/pull/132), [#136](https://github.com/luisfabib/fhircraft/pull/136))
- Fixed recursion errors when checking own type in FHIRPath invariant expressions by adding circular reference protection (e.g. a `Coding` with an invariant evaluating `is(Coding)`) ([#132](https://github.com/luisfabib/fhircraft/pull/132))
- Added missing environment variable support in `TypeSpecifier.evaluate()` ([#132](https://github.com/luisfabib/fhircraft/pull/132))
- Fixed exponential string escaping in FHIRPath expression `__repr__` methods that caused CPU crashes with deeply nested expressions ([#134](https://github.com/luisfabib/fhircraft/pull/134), fixes [#133](https://github.com/luisfabib/fhircraft/issues/133))
- Fixed missing resource context setup during `model_validate()` and `model_validate_json()` operations with dictionaries as input values ([#135](https://github.com/luisfabib/fhircraft/pull/135))
- Ensured proper type preservation during dictionary-based resource loading ([#135](https://github.com/luisfabib/fhircraft/pull/135))
- Enhanced polymorphic validation for nested FHIR resources from dictionary inputs ([#136](https://github.com/luisfabib/fhircraft/pull/136))
- Corrected certain inheritance patterns across resource classes to ensure proper class hierarchies in all FHIR versions ([#132](https://github.com/luisfabib/fhircraft/pull/132))
  
----------------- 

## v0.4.0 - 2025-11-30

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.4.0) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.3.7...0.4.0)

### Added

- Implement polymorphic serialization and deserialization support in `FHIRBaseModel` to preserve runtime type information for FHIR resources, ensuring specialized fields are not lost during serialization ([#123](https://github.com/luisfabib/fhircraft/pull/123))
- Add new FHIRPath `TypeSpecifier` class for handling type identifiers with namespace support including qualified type names like `FHIR.Patient` and `System.String` ([#124](https://github.com/luisfabib/fhircraft/pull/124))
- Implement unit conversion and handling for FHIRPath `Quantity` using the Pint library with UCUM unit definitions support, enabling robust unit-aware arithmetic and comparison FHIRPath operations ([#126](https://github.com/luisfabib/fhircraft/pull/126))

### Changed

- Update FHIRPath `is`, `as`, `ofType()`, and legacy type functions to use `TypeSpecifier` objects instead of plain strings for improved type handling ([#124](https://github.com/luisfabib/fhircraft/pull/124))
- Improve import consolidation in generated code to reduce verbosity by grouping multiple individual import lines into single grouped imports ([#125](https://github.com/luisfabib/fhircraft/pull/125))

### Fixed

- Fix contained resource serialization to preserve specialized model schemas instead of being reduced to generic base models ([#123](https://github.com/luisfabib/fhircraft/pull/123), fixes [#120](https://github.com/luisfabib/fhircraft/issues/120))
- Fix Jinja2 template to properly handle models with multiple base classes by iterating over `model.__bases__` instead of using only `model.__base__` ([#125](https://github.com/luisfabib/fhircraft/pull/125), fixes [#121](https://github.com/luisfabib/fhircraft/issues/121))
- Fix FHIRPath arithmetic and comparison operations between `Quantity` instances with different but convertible units ([#126](https://github.com/luisfabib/fhircraft/pull/126), fixes [#36](https://github.com/luisfabib/fhircraft/issues/36))

### Removed

- Remove obsolete `contained_FHIR_resource_validator` method and its assignments, superseded by polymorphic functionality ([#123](https://github.com/luisfabib/fhircraft/pull/123))

----------------- 

## v0.3.7 - 2025-11-26

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.3.7) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.3.6...0.3.7)

### Added

- Add comprehensive parent and resource tracking to `FHIRBaseModel` with FHIRPath integration to enable richer context-aware evaluation and navigation of model trees ([#114](https://github.com/luisfabib/fhircraft/pull/114))

### Changed

- Enhance `hasValue` and `getValue` functions to check for FHIR primitive values, improving correctness when inspecting primitive-valued elements ([#106](https://github.com/luisfabib/fhircraft/pull/106))
- Improve performance of FHIR primitive type checking to reduce overhead in hot paths of FHIRPath evaluation and validation ([#112](https://github.com/luisfabib/fhircraft/pull/112))
- Improve inheritance from core resources and remove the `meta.versionId` default value to avoid unintended defaults and ensure cleaner model inheritance behavior ([#118](https://github.com/luisfabib/fhircraft/pull/118))

### Fixed

- Change `ValidationError` to `TypeError` in `validate_contained_resource` to provide a more appropriate exception type for invalid contained resources ([#109](https://github.com/luisfabib/fhircraft/pull/109))
- Fix contained resource validation logic so contained resources are validated and coerced into appropriate resource models without losing data ([#113](https://github.com/luisfabib/fhircraft/pull/113))
- Add missing primitive extension fields for type choice elements across all FHIR versions ensuring primitive extensions are preserved for choice-typed elements ([#116](https://github.com/luisfabib/fhircraft/pull/116))
- Enhance string handling in `CodeGenerator` for multiline and escaped characters to prevent incorrect escaping or truncation in autogenerated model source code ([#115](https://github.com/luisfabib/fhircraft/pull/115))

----------------- 

## v0.3.6 - 2025-11-19

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.3.6) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.3.5...0.3.6)

### Changed

- Update return type of `model_construct` to `Self` to fix type hinting of return value for all `FHIRBaseModel` classes ([#99](https://github.com/luisfabib/fhircraft/pull/99))

### Fixed

- Improved handling of empty collections in FHIRPath `Is` and `As` operators to avoid errors on runtime ([#98](https://github.com/luisfabib/fhircraft/pull/98))
- Fixed the FHIRPath `replace()` fucntion to allowing empty strings `''` to be used for the substitution instead of returning an empty collection ([#100](https://github.com/luisfabib/fhircraft/pull/100))
- Improved the FHIRPath engine better handle cases where the primitive extension/id elements are requested ([#102](https://github.com/luisfabib/fhircraft/pull/102))

----------------- 

## v0.3.5 - 2025-11-19

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.3.5) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.3.4...0.3.5)

### Changed

- Updated `FHIRBaseModel` to use `ConfigDict(defer_build=True)` for deferred building, largely improving import times of Pydantic-heavy modules such as `fhircraft.resources.datatypes` ([#95](https://github.com/luisfabib/fhircraft/pull/95))
- Changed the import path for complex types from `complex_types` to `complex` and for core resources from `resources` to `core` ([#95](https://github.com/luisfabib/fhircraft/pull/95))

### Fixed

- Updated the Jinja resource template to add the missing `min_cardinality` and `max_cardinality` class variables for models inheriting from `FHIRSliceModel` ([#85](https://github.com/luisfabib/fhircraft/pull/85))
- Fixed a bug in `validate_slicing_cardinalities` raising an error when no slices are provided and the value is `None` ([#86](https://github.com/luisfabib/fhircraft/pull/86))
- Fixed the FHIRPath concatenation operation (`&`) to ensure the complete strings are concatenated and not just the initial characters ([#90](https://github.com/luisfabib/fhircraft/pull/90))
- Fixed a bug in the FHIRPath `Is`, `As`, `LegacyIs`, and `LegacyAs` classes when providing core FHIR resources as target types ([#92](https://github.com/luisfabib/fhircraft/pull/92))
- Added a validator to the `Bundle` resource models to ensure that `Bundle.entry.resource` entries are properly resolved and validated with the appropriate resource model without loosing any data ([#94](https://github.com/luisfabib/fhircraft/pull/94))
- Reorganized the complex type models for all releases to fix many of the `{model.__name__} is not fully defined` errors caused by recursive relations between complex datatype models when importing datatypes or resources ([#95](https://github.com/luisfabib/fhircraft/pull/95))

----------------- 

## v0.3.4 - 2025-11-11

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.3.4) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.3.3...0.3.4)

### Fixed
- Fixed processing of pattern and fixed values for both primitive and complex FHIR types ([#82](https://github.com/luisfabib/fhircraft/pull/82))
- Resolved bugs in type choice field construction, ensuring all possible types are supported and correctly named ([#82](https://github.com/luisfabib/fhircraft/pull/82))
- Corrected slice model construction, ensuring that slice names do not conflict within a model or with other models by prepending the parent model's name to the slice name ([#82](https://github.com/luisfabib/fhircraft/pull/82))
- Fixed linting errors in autogenerated code when defining model fields with default factories calling FHIR models ([#82](https://github.com/luisfabib/fhircraft/pull/82))
- Resolved a bug leading to some FHIR models with backbone elements having its name overriden with the backbone model's name ([#82](https://github.com/luisfabib/fhircraft/pull/82))
- Expanded the `validate_FHIR_element_pattern` validator to avoid an error when assigning patterns to primitive-valued fields ([#82](https://github.com/luisfabib/fhircraft/pull/82))
- Expand the code generator to import models used in default or pattern values in autogenerated code ([#82](https://github.com/luisfabib/fhircraft/pull/82))
- Refactor certain imports to avoid circular import errors when loading individual modules ([#83](https://github.com/luisfabib/fhircraft/pull/83))
- Reduce the overall import time of Fhircraft modeules by implementing lazy loading of the complex FHIR type models ([#83](https://github.com/luisfabib/fhircraft/pull/83))
- Fixed an error in the `List` FHIR resource model definitions ([#83](https://github.com/luisfabib/fhircraft/pull/83)).

----------------- 

## v0.3.3 - 2025-10-13

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.3.3) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.3.2...0.3.3)

### Changed

- Update `Date`, `DateTime`, and `Time` FHIR type aliases to support native Python date and time types. ([#77](https://github.com/luisfabib/fhircraft/pull/77))
- Remove large number of empty lines between code blocks in autogenerated model class definition source code. ([#78](https://github.com/luisfabib/fhircraft/pull/78))
- Update the internal `resolve_structure_definition` method to accept an optional `version` parameter, enabling version-specific resolution of StructureDefinitions. ([#79](https://github.com/luisfabib/fhircraft/pull/79))
- Add internal functionality to load local FHIR definitions in `CompositeStructureDefinitionRepository` ([#79](https://github.com/luisfabib/fhircraft/pull/79))
- Add an internal `FHIR_version` attribute to the `FactoryConfig` class for more precise version tracking during model construction ([#79](https://github.com/luisfabib/fhircraft/pull/79))
- Improve test cases for content reference resolution to include valid URL references ([#79](https://github.com/luisfabib/fhircraft/pull/79))

### Fixed

- Enhance the `_resolve_content_reference` method to support cross-resource references by splitting the `contentReference` into resource URL and path ([#79](https://github.com/luisfabib/fhircraft/pull/79), fixes [#65](https://github.com/luisfabib/fhircraft/pull/65))
- Resolve an obscure bug in the `ResourceFactory._build_element_tree_structure` method that lead to repeated calls to return erroneous results ([#79](https://github.com/luisfabib/fhircraft/pull/79))
- Refine the import and add lazy module loading to fix circular import errors raised when importing certain modules or components ([#80](https://github.com/luisfabib/fhircraft/pull/80))
- Remove unnecessary print/debug statements and redundant imports ([#80](https://github.com/luisfabib/fhircraft/pull/80))
- Suppress (expected) warnings raised during the test suite ([#80](https://github.com/luisfabib/fhircraft/pull/80))


----------------- 

## v0.3.2 - 2025-10-09

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.3.2) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.3.1...0.3.2)

### Changed

- Add an option `install_dependencies` to the `load_package` method ([#73](https://github.com/luisfabib/fhircraft/pull/73))

### Fixed

- Change the `pyyaml` dependency to allow newer versions ([#74](https://github.com/luisfabib/fhircraft/pull/72))
- Update the `load_package` method to skip loading a dependency if it has already been loaded ([#73](https://github.com/luisfabib/fhircraft/pull/73))

----------------- 

## v0.3.1 - 2025-10-09

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.3.1) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.3.0...0.3.1)

### Fixed

- Fix extraction of `package.json` while processing FHIR package dependencies ([#72](https://github.com/luisfabib/fhircraft/pull/72), fixes [#71](https://github.com/luisfabib/fhircraft/pull/71))

----------------- 

## v0.3.0 - 2025-10-07

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.3.0) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.2.0...0.3.0)

### Added
- Implement complete FHIR Mapping Language support with lexer, parser, and execution engine ([#30](https://github.com/luisfabib/fhircraft/pull/30))


- Implement missing FHIRPath math functions ([#47](https://github.com/luisfabib/fhircraft/pull/47))

- Add a complete set of autogenerated Pydantic models for all FHIR canonical core resources across R4, R4B, and R5 releases ([#55](https://github.com/luisfabib/fhircraft/pull/55))

- Implement new utility functions to dynamically import FHIR types (primitive, complex, and resource types) and enable type checking against canonical FHIR resources and generated profiles for improved (FHIRPath) type checking.
([#55](https://github.com/luisfabib/fhircraft/pull/55))


- Implement missing logic for resolving `ElementDefinition.contentReference` references in FHIR structure definitions at model build-time  ([#55](https://github.com/luisfabib/fhircraft/pull/55), fixes [#52](https://github.com/luisfabib/fhircraft/pull/52))

- Ensure correct interpretation of FHIR cardinality and requiredness. Now all Fhircraft model fields are optional, but not nullable, and presence of data elements is delegated to FHIRPath invariants as intended by the specification. ([#60](https://github.com/luisfabib/fhircraft/pull/60))

- Implement missing FHIRPath function `aggregate` ([#62](https://github.com/luisfabib/fhircraft/pull/62), closes [#61](https://github.com/luisfabib/fhircraft/pull/61))

- Implement missing FHIRPath functions added in the FHIR specification ([#62](https://github.com/luisfabib/fhircraft/pull/62), closes [#28](https://github.com/luisfabib/fhircraft/pull/28))

- Implement proper behavior of FHIRPath contextual variables `$this`, `$index`, and `$total` ([#62](https://github.com/luisfabib/fhircraft/pull/62))

- Implement FHIRPath environmental variables and add default variables `%resource`, `%context`, and `%rootResource` to the public API evaluation methods ([#62](https://github.com/luisfabib/fhircraft/pull/62))

- Improve robustness of `ResourceFactory` methods and other minor fixes ([#64](https://github.com/luisfabib/fhircraft/pull/64))
- Correctly validate constrained values in `ResourceFactory` ([#66](https://github.com/luisfabib/fhircraft/pull/66))
- Implement loading of package dependencies ([#68](https://github.com/luisfabib/fhircraft/pull/68))
- Add unit tests and fix issues in code generator ([#69](https://github.com/luisfabib/fhircraft/pull/69))

### Changed

- Implement logic to download FHIR package dependencies when downloading/loading a package ([#68](https://github.com/luisfabib/fhircraft/pull/68)) 

- Update documentation ([#23](https://github.com/luisfabib/fhircraft/pull/23))

- Update the FHIRPath `Element` access operation to return the primitive extension of a primitive FHRI element if its primitive value is not set ([#60](https://github.com/luisfabib/fhircraft/pull/60)).

- Modified the string representation of the FHIRPath classes to represent the shorthand appropriate FHIRPath notation  ([#32](https://github.com/luisfabib/fhircraft/pull/32))

- Enhance FHIR type validation and FHIRPath type operators ([#25](https://github.com/luisfabib/fhircraft/pull/25))

- Only show explicitly set values on `FHIRBaseModel.__repr__` ([#58](https://github.com/luisfabib/fhircraft/pull/58))

- Add docstrings to autogenerated model source code classes ([#55](https://github.com/luisfabib/fhircraft/pull/55)).

- Override the `model_construct` method in all `FHIRBaseModel` subclasses to include default values upon construction ([#55](https://github.com/luisfabib/fhircraft/pull/55)).

- Add Fhircraft metadata to generated source code including timestamp and release version ([#24](https://github.com/luisfabib/fhircraft/pull/24))

- Improve factory logic to avoid duplicated model names and use of class decorator keywords ([#35](https://github.com/luisfabib/fhircraft/pull/35))

- Updated behavior of the FHIRPath equivalence `~` operator to conform to additional FHIR specification constraints  ([#62](https://github.com/luisfabib/fhircraft/pull/62), closes [#29](https://github.com/luisfabib/fhircraft/pull/29))


### Fixed

- Ensure the FHIRPath `HtmlChecks` function validates for valid HTML content  ([#62](https://github.com/luisfabib/fhircraft/pull/62), closes [#44](https://github.com/luisfabib/fhircraft/pull/44))

- Improve factory logic to avoid duplicated model names and use of class decorator keywords ([#35](https://github.com/luisfabib/fhircraft/pull/35))

- Properly handle FHIR structure elements matching Python keywords ([#22](https://github.com/luisfabib/fhircraft/pull/22))

- Avoid setting subclass properties on base classes during resource construction ([#48](https://github.com/luisfabib/fhircraft/pull/48), fixes [#48](https://github.com/luisfabib/fhircraft/pull/48))

- Ensure proper validation of contained FHIR resources into appropriate resource models ([#55](https://github.com/luisfabib/fhircraft/pull/55), fixes [#53](https://github.com/luisfabib/fhircraft/pull/53)).

- Field defaults (other than `None`) are now properly added to generated source code ([#54](https://github.com/luisfabib/fhircraft/pull/54))

- Import-time behavior issues across package modules leading to circular import errors ([#54](https://github.com/luisfabib/fhircraft/pull/54) and [#69](https://github.com/luisfabib/fhircraft/pull/54)).

- Ensure correct FHIR type resolution for the FHIRPath `ofType`, `Is` and `As` functions ([#62](https://github.com/luisfabib/fhircraft/pull/62), fixes [#31](https://github.com/luisfabib/fhircraft/pull/31))

- Update the resource factory to use the correct method (`load_from_files`) for loading `StructureDefinition` from file paths, fixing issues with resource model construction ([#64](https://github.com/luisfabib/fhircraft/pull/64)) 

- Fix validation of constrained values by ensuring proper handling of `BaseModel` instances when structure definition is of a different version than the resource's ([#66](https://github.com/luisfabib/fhircraft/pull/66)) 



----------------- 

## v0.2.0 - 2025-08-12

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.2.0) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.1.1...0.2.0)

### Added
- FHIR StructureDefinition repository system for managing FHIR Structure Definitions from local, package, or online sources ([#19](https://github.com/luisfabib/fhircraft/pull/19))
- Client for the FHIR Package Registry and integration with the new repository system ([#20](https://github.com/luisfabib/fhircraft/pull/20))

### Changed
- Improved and expanded the documentation structure and content ([#18](https://github.com/luisfabib/fhircraft/pull/18), [#16](https://github.com/luisfabib/fhircraft/pull/16), [#15](https://github.com/luisfabib/fhircraft/pull/15))
- Comprehensive type safety and code quality improvements across the package ([#17](https://github.com/luisfabib/fhircraft/pull/17))

### Fixed
- Several bug fixes ([#17](https://github.com/luisfabib/fhircraft/pull/17))



----------------- 

## v0.1.1 - 2025-08-07

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.1.1) | [Full Changelog](https://github.com/luisfabib/fhircraft/compare/0.1.0...0.1.1)

### Added
- Logic to load a JSON `StructureDefinition` from a file if a string path is provided to the factory method.
- New custom warning class, `FhirPathWarning`, to distinguish (and silence) FHIRPath-related warnings.

### Fixed
- Corrected the search path of Jinja template leading to error when trying to generate code ([#10](https://github.com/luisfabib/fhircraft/pull/11))

### Changed
- Quality of life improvements ([#12](https://github.com/luisfabib/fhircraft/pull/12))
- Prepare patch 0.1.1 ([#13](https://github.com/luisfabib/fhircraft/pull/13))



----------------- 

## v0.1.0 - 2024-08-20

[GitHub Release](https://github.com/luisfabib/fhircraft/releases/tag/0.1.0)

### Added
- Initial release 🎉
