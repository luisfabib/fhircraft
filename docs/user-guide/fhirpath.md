---
icon: lucide/astroid
---

# FHIRPath Querying

This guide covers how to use [:lucide-flame: FHIRPath](https://hl7.org/fhirpath/en/) expressions in Fhircraft to query and manipulate FHIR data. FHIRPath provides a standardized way to navigate through FHIR resource structures, similar to XPath for XML documents. Fhircraft implements [:lucide-flame: FHIRPath v3.0.0 (STU 3)](https://hl7.org/fhirpath/en/) as well as the [:lucide-flame: FHIR-specific add-on](https://www.hl7.org/fhir/fhirpath.html) variables and functions, and passes every assessed case of the official HL7 FHIRPath test suites for R4, R4B and R5. See the [conformance results](../conformance/fhirpath.md).

??? abstract "Technical Documentation"

    [`fhircraft.fhir.path.engine`](../reference/fhir-path-engine.md)

## FHIRPath Basics

FHIRPath is a query language designed specifically for healthcare data. If you've worked with [XPath](https://www.w3.org/TR/xpath/) for XML or [JSONPath](https://goessner.net/articles/JsonPath/) for JSON, FHIRPath serves a similar purpose for FHIR resources. It lets you navigate through complex nested healthcare data structures using simple path expressions.

| Tool | Purpose | Example Expression |
|------|---------|-------------------|
| **XPath** | Query XML documents | `//patient/name[@use='official']/family` |
| **JSONPath** | Query JSON structures | `$.patient.name[?(@.use=='official')].family` |
| **FHIRPath** | Query FHIR resources | `Patient.name.where(use='official').family` |

FHIR resources have complex, deeply nested structures that reflect real-world healthcare complexity. Consider a patient with multiple names, addresses, and contact points, or an observation with coded values, components, and references to other resources. FHIRPath expressions handle this complexity naturally:

```python
from fhircraft import R5 as fhir

patient = fhir.Patient(
    name=[
        {"given": ["Alice"], "family": "Johnson", "use": "official"},
        {"given": ["Aly"], "family": "John", "use": "nickname"}
    ],
) 

# Without FHIRPath, you'd write loops and conditionals:
official_family_name_manual = None
for name in patient.name:
    if name.use == "official":
        official_family_name_manual = name.family
        break

# With FHIRPath, express your intent directly:
official_family_name = patient.query("Patient.name.where(use='official').family").single() # (1)!
assert official_family_name == official_family_name_manual
```

1. This expresses the same logic as the loop above but more clearly and concisely.

FHIRPath also handles edge cases automatically - missing values, lists of values, multiple matches, and type conversions work consistently across all healthcare data scenarios.

!!! info "Further reading"

    Checkout these resources for additional information:

    - [:lucide-flame: FHIRPath Specification](https://hl7.org/fhirpath/en/) - Official language specification (v3.0.0)
    - [:lucide-flame: FHIRPath Tutorial](https://hl7.org/fhirpath/N1/#tutorial) - Interactive examples (from the v2.0.0 specification)
    - [:lucide-flame: FHIR Data Types](https://hl7.org/fhir/datatypes.html) - Understanding FHIR structures



## Querying FHIR Models

When working with Fhircraft FHIR resources, you can use FHIRPath expressions directly on the resource instances. This provides the most convenient way to query FHIR data since all Fhircraft models include built-in FHIRPath methods:

```python
patient = fhir.Patient(
    name=[{"given": ["Alice"], "family": "Johnson"}],
    gender="female",
    telecom=[{"system": "phone", "value": "555-0123"}]
) # (1)!

# Query directly on the resource using built-in methods
family_names = patient.query("Patient.name.family") # (2)!
gender = patient.query("Patient.gender") # (3)!
has_phone = patient.query("Patient.telecom.where(system='phone').exists()") # (4)!

assert family_names == ["Johnson"]
assert gender == ["female"]
assert has_phone == [True]
```

1. This creates a patient with name, gender, and contact information.
2. This extracts all family names directly from the patient object.
3. This gets the gender value as a one-element list.
4. This checks if the patient has any phone numbers.

The FHIR model methods automatically handle environment setup and provide the simplest interface for most use cases.

### Unknown Elements

An element that exists but holds no value gives an empty collection. An element that the type does not define at all is an error, so typos do not go unnoticed:

```python
from fhircraft.exceptions import FHIRPathEvaluationError

assert patient.query("Patient.deceased") == []  # (1)!

try:
    patient.query("Patient.name.given1")
except FHIRPathEvaluationError as error:
    assert "HumanName has no element 'given1'" in str(error)  # (2)!
```

1. `deceased[x]` is an element of `Patient`, it just has no value here.
2. The message names the location and its type: `'Patient.name[0]': HumanName has no element 'given1'.`

The check uses the type of the data, so it also applies to raw dictionaries with a `resourceType` when the FHIR release is known (`%fhirRelease`). It is not made for untyped dictionaries and objects, for the results of `children()`, `descendants()` and `repeat()`, whose items have no common type, or for elements declared as any resource (`Bundle.entry.resource`). The base name of a type-choice element is checked against all of its types: `Observation.value.unit` is valid even when the value is a string.

A type cast (`as`, `as()`, `ofType()`) gives its result the type it names, even when nothing in the input has that type. `(Observation.value as Period).unit` is an error because a `Period` has no `unit`, whatever the type of the value, while `(Observation.value as Period).start` gives an empty collection when the value is a `Quantity`.

To evaluate unknown elements to an empty collection instead, set the `fhirpath_unknown_elements` configuration option (or the `FHIRCRAFT_FHIRPATH_UNKNOWN_ELEMENTS=true` environment variable):

```python
from fhircraft.config import override_config

with override_config(fhirpath_unknown_elements=True):
    assert patient.query("Patient.name.given1") == []
```

### Order of `children()` and `descendants()`

The FHIRPath specification leaves the order of the results of `children()` and `descendants()` undefined, so the order-dependent functions `first()`, `last()`, `tail()`, `skip()`, `take()` and the indexer (`[0]`) raise a `FHIRPathEvaluationError` on them. This also applies to every collection derived from them, such as `descendants().where(system = 'phone').first()`. Functions that do not depend on order (`where()`, `select()`, `exists()`, `count()`, `single()`, ...) still work on these collections:

```python
from fhircraft.exceptions import FHIRPathEvaluationError

assert patient.query("Patient.children().exists()") == [True]

try:
    patient.query("Patient.children().first()")
except FHIRPathEvaluationError as error:
    assert "first() depends on the order of its input" in str(error)
```

Fhircraft returns children in the order their elements are declared, so if you rely on that order you can allow these functions with the `fhirpath_unordered_subsetting` configuration option (or the `FHIRCRAFT_FHIRPATH_UNORDERED_SUBSETTING=true` environment variable):

```python
from fhircraft.config import override_config

with override_config(fhirpath_unordered_subsetting=True):
    first_child = patient.query("Patient.children().first()")
```


??? abstract "Technical Documentation"

    [`fhircraft.fhir.path.mixin`](../reference/fhir-path-mixin.md)

## Querying Non-FHIR Data

When you need to query raw dictionaries, JSON data, or other data structures that aren't Fhircraft FHIR models, use the engine interface directly. This gives you control over expression parsing and evaluation:

```python
from fhircraft.fhir.path import parse_fhirpath 

# Raw dictionary data (e.g., from an API or JSON file)
patient_dict = {
    "name": [{"given": ["Alice"], "family": "Johnson"}],
    "gender": "female"
} # (1)!

# Parse an expression once for reuse
name_expr = parse_fhirpath("name.family") # (2)!

# Evaluate against the dictionary data
family_names = name_expr.values(patient_dict) # (3)!
assert family_names == ["Johnson"]
```

1. This works with raw dictionary data that matches FHIR structure.
2. This parses the FHIRPath expression once and creates a reusable expression object.
3. This evaluates the parsed expression against the dictionary data.
The low-level `evaluate()` interface takes a `FHIRPathCollection` and a
`FHIRPathEnvironment`. The convenience methods `values()`, `single()`, and
`count()` wrap raw input and initialize the FHIR environment automatically.
For a dictionary with a `resourceType` key, `%resource` and `%rootResource`
refer to that dictionary.

## Evaluating Expressions

Healthcare data often contains fields with variable cardinality: a query may match no values, one value, or many. Call `model.query(expression, **environment_variables)` to evaluate an expression without modifying the model. It returns a `FHIRPathCollection`: a list-like result whose items are the matched values themselves, not wrapper objects. It compares and behaves like a regular Python list, so you can iterate over it, index it, slice it, or pass it to code that expects a list.

| Method | Purpose | Returns |
|--------|---------|---------|
| `model.query(expression, **environment_variables)` | Get all values matching an expression | `FHIRPathCollection` (a list of values) |

A query with no matches returns an empty collection (`[]`). For example, `patient.query("Patient.gender")` is `[]` when gender is absent, and `patient.query("Patient.gender") == ["female"]` when it is present.

### Getting one result

For convenience, a `FHIRPathCollection` also provides Python methods to retrieve values directly:

| Method | Result |
|--------|--------|
| `results.first()` | First value, or `None` if empty |
| `results.last()` | Last value, or `None` if empty |
| `results.single()` | The only value, or `None` if empty; raises `ValueError` if there is more than one |

These methods are called on the **Python result collection** after evaluation. By contrast, FHIRPath functions such as `.first()` inside the expression operate as part of the query and still produce a collection. Use `.single()` on that result when you want the value itself:

```python
family_names = patient.query("Patient.name.family")
assert family_names == ["Johnson"]
assert family_names.first() == "Johnson"
assert patient.query("Patient.identifier").single() is None
```

Use `single()` when the expression is expected to match at most one value. If multiple matches are possible, keep the collection or choose `first()` / `last()` intentionally. An empty result and a single result whose value is `None` both yield `None` from these convenience methods; check the collection length when that distinction matters.

FHIRPath cardinality functions still compose with the expression itself:

!!! example "Working with Collections"

    ```python
    patient = fhir.Patient(
        name=[
            {"given": ["John"], "family": "Smith"},
            {"given": ["Johnny"], "family": "Smith", "use": "nickname"}
        ],
        telecom=[
            {"system": "phone", "value": "555-0123", "use": "home"},
            {"system": "phone", "value": "555-0456", "use": "work"},
            {"system": "email", "value": "john@example.com"}
        ]
    ) # (1)!

    all_phones = patient.query("Patient.telecom.where(system='phone').value") # (2)!
    assert all_phones == ["555-0123", "555-0456"]

    assert patient.query("Patient.gender") == [] # (3)!

    first_name = patient.query("Patient.name.given.first()").single() # (4)!
    last_phone = patient.query("Patient.telecom.where(system='phone').value.last()").single() # (5)!
    assert first_name == "John"
    assert last_phone == "555-0456"

    assert patient.query("Patient.birthDate.exists()") == [False] # (6)!
    assert patient.query("Patient.telecom.where(system='phone').count()") == [2] # (7)!
    ```

    1. This creates a patient with multiple names and contact methods.
    2. This gets all phone numbers as a list, regardless of how many exist.
    3. A missing element yields an empty list.
    4. FHIRPath `first()` selects the first given name; Python `single()` extracts that one result value.
    5. FHIRPath `last()` selects the final phone number; Python `single()` extracts that one result value.
    6. `exists()` tests for presence.
    7. `count()` counts the matches.

## Patching FHIR Models

Modifications go through `model.patch`, which offers the [FHIRPatch](https://hl7.org/fhir/fhirpatch.html) operations, with FHIRPath expressions selecting the location. Locations that do not exist yet can be added to: missing parents are created on demand, and plain dictionaries are validated into the expected model type.

| Operation | Purpose | Error behavior |
|-----------|---------|----------------|
| `patch.add(expression, value)` | Append to a repeating element, or assign a single-valued one | Never fails for a missing location |
| `patch.insert(expression, value, index)` | Insert into a repeating element at a position | Raises `FHIRPathEvaluationError` for single-valued elements or an out-of-range index |
| `patch.replace(expression, value)` | Replace the value at every match | Raises `FHIRPathEvaluationError` if nothing matches |
| `patch.delete(expression)` | Delete every match | Raises `FHIRPathEvaluationError` if nothing matches or the element is required |
| `patch.move(expression, source, destination)` | Reorder entries of a repeating element | Raises `FHIRPathEvaluationError` for out-of-range indices |

Each operation is atomic: if it fails, the model is left unchanged.

!!! example "Patching Data"

    ```python
    patient = fhir.Patient(
        gender="male",
        name=[{"family": "Smith"}],
        telecom=[{"system": "fax", "value": "555-0199"}]
    )

    patient.patch.add("Patient.name", {"family": "Doe"}) # (1)!
    patient.patch.add("Patient.address[0].line", "1 Main St") # (2)!
    patient.patch.replace("Patient.gender", "female") # (3)!
    patient.patch.move("Patient.name", 0, 1) # (4)!
    patient.patch.delete("Patient.telecom.where(system='fax')") # (5)!

    assert patient.query("Patient.name.family") == ["Doe", "Smith"]
    assert patient.query("Patient.address.line") == ["1 Main St"]
    assert patient.query("Patient.gender") == ["female"]
    assert patient.query("Patient.telecom") == []
    ```

    1. This appends a new name; the dictionary is converted into a `HumanName`.
    2. This creates the missing address and adds a line to it.
    3. This overwrites the existing gender.
    4. This moves the first name to the second position.
    5. This removes all fax numbers.

## Environment Variables

FHIRPath supports [:lucide-flame: Environment Variables](https://hl7.org/fhirpath/en/#environment-variables) that provide context during expression evaluation. Environment variables are prefixed with `%` and usually contain metadata or information from outside the evaluation context.

### Available Environment Variables


Fhircraft automatically provides several standard environment variables that give you access to contextual or external information during FHIRPath expression evaluation. These variables follow the FHIRPath specification and provide access to the current evaluation context, resource hierarchy, and system constants.

| Variable | Description | Example Value |
|----------|-------------|---------------|
| `%context` | The original node on which the expression is evaluated | `HumanName` |
| `%resource` | The resource containing the original context, or the context itself if it is a resource | `Patient` |
| `%rootResource` | The root resource in the hierarchy (usually the same as `%resource`) | `Bundle` |
| `%ucum` | The URL for the Unified Code for Units of Measure system | `http://unitsofmeasure.org` |
| `%loinc` | The URL for the LOINC code system | `http://loinc.org` |
| `%sct` | The URL for the SNOMED CT code system | `http://snomed.info/sct` |
| `` %`vs-[name]` `` | The canonical URL of the core value set `[name]` | `http://hl7.org/fhir/ValueSet/administrative-gender` |
| `` %`ext-[name]` `` | The canonical URL of the core extension `[name]` | `http://hl7.org/fhir/StructureDefinition/patient-birthTime` |
| `%fhirRelease` | The FHIR release version of the node being evaluated in the expression | `R4B` |
| `%terminologyService` | An optional caller-supplied terminology service used by `memberOf()`, `subsumes()`, and `subsumedBy()` | _(implementation object)_ |

```python
patient = fhir.Patient(
    id="patient-123",
    name=[{"given": ["Alice"], "family": "Johnson"}]
)
name = patient.name[0]

print(type(name.query("%context").single())) # (1)!
#> <class 'fhircraft.fhir.resources.datatypes.R5.complex.human_name.HumanName'>

print(type(patient.query("%resource").single())) # (2)!
#> <class 'fhircraft.fhir.resources.datatypes.R5.core.patient.Patient'>

print(type(patient.query("%rootResource").single())) # (3)!
#> <class 'fhircraft.fhir.resources.datatypes.R5.core.patient.Patient'>

print(patient.query("%ucum").single()) # (4)!
#> http://unitsofmeasure.org

print(patient.query("%fhirRelease").single()) # (5)!
#> R5
```

1. This accesses the current evaluation context (the name).
2. This accesses the current resource being evaluated.
3. This accesses the root resource in the evaluation hierarchy.
4. This accesses the official UCUM units system URL.
5. This accesses the FHIR Release label of the patient resource.

During a single evaluation, `%context`, `%resource`, and `%rootResource` stay
fixed as the expression traverses children, including contained resources.
Collection functions instead change `$this` and `$index` for their current item.
Starting a new evaluation on a contained resource makes that resource
`%resource` and its outer resource `%rootResource`. For element invariants,
`%context` is the particular element being validated.

### Custom Environment Variables

Pass custom environment variables as keyword arguments to `query()` or a patch operation. The keyword name is written without `%`; the expression uses the corresponding `%`-prefixed name. List-valued variables are FHIRPath collections. Explicitly supplied standard
variables take precedence over inferred defaults; supplying `None` represents
an empty value.

```python
patient = fhir.Patient(name=[
    {"use": "official", "family": "Johnson"},
    {"use": "nickname", "family": "Smith"},
])
assert patient.query("Patient.name.where(use = %myUse).family", myUse="nickname") == ["Smith"]

patient.patch.replace(
    "Patient.name.where(use = %myUse).family", "Jones", myUse="nickname"
)
assert patient.query("Patient.name.where(use = 'nickname').family") == ["Jones"]
```

For low-level evaluation, create a `FHIRPathEnvironment` and pass it to
`evaluate()`:

```python
from fhircraft.fhir.path.collection import FHIRPathCollection
from fhircraft.fhir.path.environment import FHIRPathEnvironment

env = FHIRPathEnvironment.from_environmental(myUse="official").with_fhir_environment(patient)
result = parse_fhirpath("name.where(use = %myUse).family").evaluate(
    FHIRPathCollection([patient]), env
)
assert result == ["Johnson"]
```

`set_environmental()` and `set_contextual()` accept names with or without
their prefixes; `get()` requires the `%` or `$` prefix. `copy()` and
`with_context()` return shallow copies, so their variable dictionaries are
independent but referenced values are shared. Direct engine evaluation expects
a `FHIRPathEnvironment`, not a plain dictionary.

## Contextual Variables

FHIRPath provides contextual variables that give you access to the current evaluation state during collection iteration. These variables start with `$` and are automatically managed by the FHIRPath engine as it processes collections and filters.They become particularly useful when working with collection functions like `where()`, `select()`, or `repeat()`.

!!! tip "Contextual Variables vs Environment Variables"

    Unlike environment variables (which start with `%` and contain external context), contextual variables reflect the current position and state within the FHIRPath evaluation itself. Contextual variables change automatically as the FHIRPath engine processes collections, while environment variables remain constant throughout the entire evaluation.

### Available Contextual Variables

| Variable | Description | Type | Example Use Case |
|----------|-------------|------|------------------|
| `$this` | The current item being evaluated in a collection | `Any` | Filtering or transforming collection items |
| `$index` | The zero-based index of the current item within the collection | `int` | Accessing position-specific logic |
| `$total` | Accumulator variable used within `aggregate()` function | `Any` | Storing intermediate results during aggregation |

!!! example "Using `$this` in Collection Filtering"

    The `$this` variable refers to the current item when iterating through collections:

    ```python
    patient = fhir.Patient(
        name=[
            {"given": ["John"], "family": "Smith", "use": "official"},
            {"given": ["Johnny"], "family": "Smith", "use": "nickname"},
            {"given": ["J"], "family": "Smith", "use": "usual"}
        ]
    ) # (1)!

    # Filter names using $this to reference the current name object
    official_names = patient.query("Patient.name.where($this.use = 'official')") # (2)!

    # Use $this for complex conditions
    short_nicknames = patient.query("Patient.name.where($this.use = 'nickname' and $this.given.length() <= 2)") # (3)!
    ```

    1. This creates a patient with multiple name entries using different use codes.
    2. This filters names where the current name object has use='official'.
    3. This combines multiple conditions using $this to reference the current name being queried.

!!! example "Using `$index` for Position-Based Logic"

    The `$index` variable provides the zero-based position of the current item:

    ```python
    patient = fhir.Patient(
        telecom=[
            {"system": "phone", "value": "555-0123"},
            {"system": "email", "value": "john@example.com"},
            {"system": "phone", "value": "555-0456"}
        ]
    ) # (1)!

    # Get the first contact method using index
    first_contact = patient.query("Patient.telecom.where($index = 0)") # (2)!

    # Get even-positioned items (0, 2, 4, etc.)
    even_contacts = patient.query("Patient.telecom.where($index mod 2 = 0)") # (3)!
    ```

    1. This creates a patient with multiple contact methods.
    2. This selects only the first contact method using the index.
    3. This selects contact methods at even positions using modulo arithmetic.

!!! example "Using `$total` in Aggregate Functions"

    The `$total` variable is an accumulator used within the `aggregate()` function to build up results:

    ```python
    from fhircraft.fhir.path import parse_fhirpath
    from fhircraft.fhir.path.collection import FHIRPathCollection
    from fhircraft.fhir.path.environment import FHIRPathEnvironment

    # Sum all values using $total as accumulator
    numbers = FHIRPathCollection([1, 2, 3, 4, 5])
    env = FHIRPathEnvironment.empty()
    total_sum = parse_fhirpath("aggregate($this + $total, 0)").evaluate(numbers, env).single() # (1)!
    assert total_sum == 15

    # Find minimum value using $total for comparison
    min_value = parse_fhirpath("aggregate(iif($total.empty(), $this, iif($this < $total, $this, $total)))").evaluate(numbers, env).single() # (2)!
    assert min_value == 1

    # Calculate average using $total accumulation
    avg_calc = parse_fhirpath("aggregate($total + $this, 0)").evaluate(numbers, env).single()  # (3)!
    average = avg_calc / len(numbers)
    assert average == 3.0
    ```

    1. This accumulates a sum, starting $total at 0 and adding each $this value to it.
    2. This finds the minimum by comparing each $this with the accumulated $total minimum.
    3. This shows how $total accumulates the sum, which can then be used to calculate average.

## FHIRPath Type System

FHIRPath expressions operate with their own type system that is distinct from FHIR resource types. Understanding this distinction helps you work effectively with FHIRPath evaluation results and type checking operations.

Fhircraft implements FHIRPath's native type system using specialized literal classes in the engine. Each literal class derives from the abstract `FHIRPathLiteral` base class. These types handle FHIRPath-specific operations like date arithmetic, quantity comparisons, and precision handling that go beyond what standard FHIR types provide.

FHIRPath defines its own literal types that are separate from FHIR resource types:

| FHIRPath Type | FHIR Type |
|---------------|-----------|
| `System.Boolean` | `FHIR.boolean` |
| `System.Integer` | `FHIR.integer`, `FHIR.positiveInt`, `FHIR.unsignedInt` |
| `System.Long` | `FHIR.integer64` |
| `System.Decimal` | `FHIR.decimal` |
| `System.String` | `FHIR.string`, `FHIR.code`, `FHIR.uuid`, `FHIR.oid`, `FHIR.uri`,`FHIR.id`, `FHIR.markdown`, `FHIR.base64binary` |
| `System.Date` | `FHIR.date` |
| `System.Time` | `FHIR.time` |
| `System.DateTime` | `FHIR.dateTime`, `FHIR.instant` |
| `System.Quantity` | `FHIR.Quantity` |

FHIRPath Long literals use an uppercase `L` suffix (for example, `42L` or `-42L`) and are limited to the signed 64-bit range.

Some of these literal types support FHIRPath-specific aritmethical and comparison operations that aren't available in standard FHIR types, such as unit conversion between quantities with compatible UCUM units and partial dates/times.

!!! example "FHIRPath specific type operations"

    ```python
    from fhircraft.fhir.path.engine.literals import Quantity, Date, DateTime

    # FHIRPath Quantity with unit conversion
    bp_systolic = Quantity(120000, "Pa")
    bp_kpa = Quantity(120, "kPa") 

    # FHIRPath handles unit conversion automatically
    print(bp_systolic == bp_kpa)  # (1)!
    #> True

    # FHIRPath Date with partial precision
    partial_date = Date("@2023-03")  # (2)!
    print(f"Year: {partial_date.year}, Month: {partial_date.month}, Day: {partial_date.day}")
    #> Year: 2023, Month: 3, Day: None
    ```

    1. This demonstrates automatic unit conversion between mmHg and kPa.
    2. This creates a partial date with only year and month specified.


### Type Namespaces

FHIRPath type specifiers support namespaces to distinguish between different type systems. 
When no namespace is specified, the name is looked up in the `FHIR` namespace first and then in the `System` namespace. Type names are case-sensitive: `boolean` is the FHIR type and `Boolean` the System type, so `Patient.active is Boolean` is `false`. The namespace resolution uses the `%fhirRelease` environment variable to determine which FHIR version's types to use:

```python
# These are equivalent - FHIR is the default namespace
is_patient_explicit = patient.query("Patient is FHIR.Patient")[0] # (1)!
is_patient_implicit = patient.query("Patient is Patient")[0] # (2)!

print(f"Explicit namespace: {is_patient_explicit}")
#> Explicit namespace: True
print(f"Implicit namespace: {is_patient_implicit}")
#> Implicit namespace: True

# Check for complex types with explicit namespace
has_name = patient.query("Patient.name.first() is FHIR.HumanName") == [True] # (3)!
print(f"Has HumanName: {has_name}")

# Use namespace for primitive types
birth_is_date = patient.query("Patient.birthDate is FHIR.date") == [True] # (4)!
print(f"Birth date is FHIR.date: {birth_is_date}")
```

1. This explicitly uses the FHIR namespace to check for Patient type.
2. This implicitly uses the FHIR namespace (default behavior).
3. This checks if name is a FHIR HumanName type using explicit namespace.
4. This checks if birth date is a FHIR date type using explicit namespace.

Both `FHIR` and `System` type namespaces are supported. A name that neither the
`FHIR` nor the `System` namespace defines raises an error, except under an explicit
`System` namespace, where `Patient is System.Patient` is simply `false`.

### Type Information

The `type()` function returns the type of each item as a `SimpleTypeInfo` (primitive types) or `ClassInfo` (complex types and resources), from `fhircraft.fhir.path.type_structures`. Their `namespace`, `name` and `baseType` elements can be navigated like any other:

```python
patient = fhir.Patient(name=[{"family": "Johnson"}])

print(patient.query("Patient.type().name")[0])
#> Patient
print(patient.query("Patient.type().baseType")[0])
#> FHIR.DomainResource
print(patient.query("Patient.name.first().type().namespace")[0])
#> FHIR
print(patient.query("1.type().name")[0])
#> Integer
```


### Type Checking in FHIRPath

FHIRPath provides `is` and `as` operators for type checking and casting. These operators work with type specifiers that can optionally include namespaces:

```python
patient = fhir.Patient(id="ID1234") # (1)!

print(patient.query("Patient.id is id")[0])
#> True

print(patient.query("Patient.id is FHIR.id")[0])
#> True

print(patient.query("Patient.id is FHIR.integer")[0])
#> False
```

### Type Choice Elements

FHIRPath addresses a type choice element (`Observation.value[x]`) by its base name, `value`, whatever type the value has. Use `ofType()`, `is` or `as` to select a type:

```python
observation = fhir.Observation(
    status="final", code={"text": "Weight"}, valueQuantity={"value": "70.00", "unit": "kg"}
)

print(observation.query("Observation.value.ofType(Quantity).value")[0])
#> 70.00
print(observation.query("Observation.value is Quantity")[0])
#> True
```

The typed names used in JSON (`Observation.valueQuantity`) are not part of FHIRPath, and Fhircraft raises a `FHIRPathEvaluationError` for them:

```python
from fhircraft.exceptions import FHIRPathEvaluationError

try:
    observation.query("Observation.valueQuantity")
except FHIRPathEvaluationError as error:
    print("rejected")
#> rejected
```

To accept typed names anyway, set the `fhirpath_typed_choice_names` configuration option (or the `FHIRCRAFT_FHIRPATH_TYPED_CHOICE_NAMES=true` environment variable). A typed name then returns the value only if it has that type:

```python
from fhircraft.config import override_config

with override_config(fhirpath_typed_choice_names=True):
    print(observation.query("Observation.valueQuantity.value")[0])
#> 70.00
```

This applies to queries only. [Patch operations](#patching-fhir-models), the mapper and constraint validation keep accepting typed names, because a patch location such as `Observation.valueString` tells Fhircraft which type to write.

For raw dictionaries, `Observation.value` finds the typed key (`valueQuantity`) when the dictionary has a `resourceType` and the FHIR release is known from the `%fhirRelease` environment variable. Without them, keys are looked up literally, as for any other data.

## Terminology Functions

Fhircraft implements the [:lucide-flame: FHIR-specific FHIRPath terminology functions](https://www.hl7.org/fhir/fhirpath.html#functions) — `memberOf()`, `subsumes()`, and `subsumedBy()`. These functions perform code-system lookups and value-set validation at query time, and they require a terminology service to be configured before they produce results.

When no terminology service is present, all three functions return an empty collection rather than raising an error, so existing expressions remain safe in environments where terminology validation is not needed.

### Providing a Terminology Service

You can supply a terminology service in two ways:

**Global configuration** — registers a default service used for all FHIRPath evaluations:

```python
from fhircraft import configure
from fhircraft.fhir.terminology import TerminologyService

class MyTerminologyService:
    def validate_valueset_code(self, *, url, code, system=None, version=None, display=None):
        # Delegate to a real terminology server, e.g. HAPI FHIR
        ...

    def codesystem_subsumes(self, codeA, codeB, system=None, version=None):
        ...

    def codesystem_lookup(self, *, code, system=None, version=None):
        ...

    def validate_codesystem_code(self, *, url=None, code=None, version=None, display=None):
        ...

configure(terminology_service=MyTerminologyService())
```

**Per-evaluation via environment variable** — passes a service only for a specific expression, overriding the global one:

```python
result = patient.query(
    "Patient.gender.memberOf('http://hl7.org/fhir/ValueSet/administrative-gender')",
    terminologyService=MyTerminologyService()
)
```
