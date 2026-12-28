"""
FHIR adds (compatible) functionality to the set of common FHIRPath functions. Some of these functions
are candidates for elevation to the base version of FHIRPath when the next version is released.
"""

__all__ = [
    "Extension",
    "TypeChoice",
    "HasValue",
    "GetValue",
    "Resolve",
    "HtmlChecks",
    "MemberOf",
    "Subsumes",
    "SubsumedBy",
    "Slice",
    "ConformsTo",
    "Comparable",
    "ElementDefinition",
    "CheckModifiers",
]

import warnings
import re
import sys
from decimal import Decimal as PythonDecimal
from html.parser import HTMLParser
from xml.etree import ElementTree as ET
from pydantic import ValidationError
from fhircraft.config import get_config
from typing import Any

from fhircraft.fhir.path.accessors import ElementAccessor
from fhircraft.fhir.resources.base.choice import get_type_choices
from fhircraft.fhir.path.engine.core import (
    Element,
    FHIRPathNode,
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathException,
    FHIRPathFunction,
    Invocation,
    Literal,
)
from fhircraft.fhir.path.engine.equality import Equals
from fhircraft.fhir.path.engine.filtering import Where
from fhircraft.fhir.path.engine.environment import EnvironmentVariable
from fhircraft.fhir.path.engine.literals import Date, DateTime, Quantity, String, Time
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.terminology import TerminologyService
from fhircraft.fhir.resources.datatypes.registry import get_fhir_type_by_url
from fhircraft.fhir.resources.datatypes.utils import is_fhir_primitive
from fhircraft.exceptions import (
    FHIRPathEvaluationError,
    FHIRPathTypeError,
    FHIRPathWarning,
)
from fhircraft.fhir.path.conversion import validate_fhirpath_parameter


def _get_terminology_service(
    environment: FHIRPathEnvironment,
) -> TerminologyService | None:
    service = environment.get("%terminologyService", None)
    if service is not None:
        return service
    return get_config().terminology_service


class Extension(FHIRPathFunction):
    """
    A representation of the FHIRPath [`extension()`](https://build.fhir.org/fhirpath.html#functions) function.

    Attributes:
        url (FHIRPathNode): Expression giving the URL of the extensions to select, such as a
            string literal or an environment variable (`%`ext-patient-birthTime``).

    Note:
        This class is a syntactical shortcut equivalent to:

            Invocation(Element('extension'), Where(Equals(Element('url'), url)))
    """

    def __init__(self, url: str | FHIRPathNode):
        if isinstance(url, str):
            url = Literal(url)
        if not isinstance(url, FHIRPathNode):
            raise FHIRPathException(
                "Extension() argument must be a string literal or a valid FHIRPath."
            )
        self.url = url

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Filters the input collection for items named `extension` with the given `url`.
        Will return an empty collection if the input collection is empty or the url is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If the url evaluates to more than one item or to a value that
                is not a String.
        """
        url = self._evaluate_argument(self.url, collection, environment)
        if not collection or not url:
            return FHIRPathCollection()
        url = self.validate_parameter(url.single(), (String,)).to_python()
        if not url:
            return FHIRPathCollection()
        return Invocation(
            Element("extension"),
            Where(
                Equals(
                    Element("url"),
                    FHIRPathCollection([FHIRPathCollectionItem.wrap(url)]),
                )
            ),
        ).evaluate(collection, environment)

    def __eq__(self, other):
        return isinstance(other, Extension) and str(other.url) == str(self.url)

    def __hash__(self):
        return hash(str(self.url))


class TypeChoice(FHIRPathNode):

    def __init__(self, type_choice_name: str | Literal):
        if isinstance(type_choice_name, Literal):
            type_choice_name = type_choice_name.value
        if not isinstance(type_choice_name, str):
            raise FHIRPathException("TypeChoice() argument must be a string.")
        self.type_choice_name = type_choice_name

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        return FHIRPathCollection(
            FHIRPathCollectionItem(
                getattr(item.value, field),
                accessor=ElementAccessor.for_container(item.value, field),
            )
            for item in collection._items
            for field in self._choice_fields(item.value)
            if getattr(item.value, field, None)
        )

    def _choice_fields(self, container: Any) -> list[str]:
        """Fields or keys of *container* holding the type choice element."""
        if isinstance(container, dict):
            base = self.type_choice_name
            return [
                key
                for key in container
                if isinstance(key, str)
                and key.startswith(base)
                and key[len(base) : len(base) + 1].isupper()
            ]
        spec = next(
            (
                spec
                for spec in get_type_choices(container).values()
                if spec.base == self.type_choice_name
            ),
            None,
        )
        return [spec.field] if spec is not None else []

    def __str__(self):
        return f"{self.type_choice_name}[x]"

    def __repr__(self):
        return f"{self.type_choice_name}[x]"

    def __eq__(self, other):
        return (
            isinstance(other, TypeChoice)
            and other.type_choice_name == self.type_choice_name
        )

    def __hash__(self):
        return hash((self.type_choice_name))


class HasValue(FHIRPathFunction):
    """
    A representation of the FHIRPath [`hasValue()`](https://build.fhir.org/fhirpath.html#functions) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns true if the input collection contains a single value which is a FHIR primitive, and it has a primitive
        value (e.g. as opposed to not having a value and just having extensions). Otherwise, the return value is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        if len(collection) != 1:
            has_primitive_value = False
        else:
            value = collection[0]
            if isinstance(value, Date):
                value = value.to_date()
            elif isinstance(value, Time):
                value = value.to_time()
            elif isinstance(value, DateTime):
                value = value.to_datetime()
            has_primitive_value = value is not None and is_fhir_primitive(value)
        return FHIRPathCollection([FHIRPathCollectionItem.wrap(has_primitive_value)])


class GetValue(FHIRPathFunction):
    """
    A representation of the FHIRPath [`getValue()`](https://build.fhir.org/fhirpath.html#functions) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Return the underlying system value for the FHIR primitive if the input collection contains a single
        value which is a FHIR primitive, and it has a primitive value (see discussion for hasValue()). Otherwise the return value is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        if len(collection) != 1:
            return FHIRPathCollection()
        else:
            value = collection[0]
            if isinstance(value, Date):
                value = value.to_date()
            elif isinstance(value, Time):
                value = value.to_time()
            elif isinstance(value, DateTime):
                value = value.to_datetime()

            has_primitive_value = value is not None and is_fhir_primitive(value)
            return FHIRPathCollection(
                [FHIRPathCollectionItem.wrap(getattr(value, "value", value))]
                if has_primitive_value
                else []
            )


class Resolve(FHIRPathFunction):
    """
    A representation of the FHIRPath [`resolve()`](https://build.fhir.org/fhirpath.html#functions) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        For each item in the collection, if it is a string that is a `uri` (or `canonical` or `url`), locate the target of the
        reference, and add it to the resulting collection. If the item does not resolve to a resource, the item is ignored
        and nothing is added to the output collection.

        The items in the collection may also represent a `Reference`, in which case the `Reference.reference` is resolved.
        If the input is empty, the output will be empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        from fhircraft.fhir.resources.base import StringBase

        output_collection = FHIRPathCollection()
        for item in collection._items:
            value = item.value
            if not (
                (isinstance(value, dict) and (resource_url := value.get("reference")))
                or (
                    resource_url := (
                        getattr(value, "reference", None)
                        or getattr(value, "display", None)
                    )
                )
                or ((resource_url := value))
            ) or not isinstance(resource_url, (str, StringBase)):
                continue
            if resource_url.startswith("http://"):
                # Resolving URLs is not supported
                warnings.warn(
                    f"Resolving external URLs is not supported. Skipping resolution of '{resource_url}'.",
                    FHIRPathWarning,
                )
                continue
            elif resource_url.startswith("#"):
                # Internal reference
                resource = environment.get("%resource", None)
                if not resource:
                    # If we can't find the resource in the environment, we can't resolve internal references, so we skip it
                    continue
                # Get contained resources from the parent resource
                if isinstance(resource, dict):
                    contained_resources = resource.get("contained", [])
                elif hasattr(resource, "contained"):
                    contained_resources = getattr(resource, "contained", [])
                else:
                    continue

                # Search for the referenced resource in the contained resources
                for index, contained in enumerate(contained_resources):
                    if (
                        isinstance(contained, dict)
                        and contained.get("id") == resource_url[1:]
                    ) or (getattr(contained, "id", None) == resource_url[1:]):
                        output_collection.append(
                            FHIRPathCollectionItem(
                                contained,
                                self._contained_accessor(item.accessor, resource, index),
                            )
                        )
                        break
            else:
                # Invalid strings
                continue
        return output_collection

    @staticmethod
    def _contained_accessor(
        reference: ElementAccessor | None, resource: Any, index: int
    ) -> ElementAccessor | None:
        """Accessor of entry *index* of `resource.contained`, within the chain of *reference* if *resource* is part of it."""
        accessor = reference
        while accessor is not None and accessor.get() is not resource:
            accessor = accessor.parent
        if accessor is None:
            return ElementAccessor.for_container(resource, "contained", index)
        contained = accessor.child("contained")
        return contained.at(index) if contained is not None else None


class HtmlChecks(FHIRPathFunction):
    """
    A representation of the FHIRPath [`htmlChecks()`](https://build.fhir.org/fhirpath.html#functions) function.
    """

    # Allowed HTML elements based on HTML 4.0 chapters 7-11 (except section 4 of chapter 9) and 15
    ALLOWED_ELEMENTS = {
        # Text formatting (chapter 7)
        "b",
        "big",
        "i",
        "s",
        "small",
        "tt",
        "u",
        "strong",
        "em",
        "dfn",
        "code",
        "samp",
        "kbd",
        "var",
        "cite",
        "abbr",
        "acronym",
        "sub",
        "sup",
        "span",
        "bdo",
        # Lists (chapter 10)
        "ul",
        "ol",
        "li",
        "dl",
        "dt",
        "dd",
        # Tables (chapter 11)
        "table",
        "caption",
        "thead",
        "tbody",
        "tfoot",
        "colgroup",
        "col",
        "tr",
        "th",
        "td",
        # Block elements (chapter 8)
        "div",
        "p",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "blockquote",
        "pre",
        "address",
        # Links and images (chapter 15 + special allowance)
        "a",
        "img",
        # Line breaks
        "br",
        "hr",
    }

    # Forbidden elements that must not be present
    FORBIDDEN_ELEMENTS = {
        "head",
        "body",
        "html",
        "script",
        "form",
        "input",
        "button",
        "select",
        "textarea",
        "base",
        "link",
        "meta",
        "title",
        "style",
        "object",
        "embed",
        "applet",
        "frame",
        "frameset",
        "iframe",
        "noframes",
    }

    # Event attributes that are not allowed
    EVENT_ATTRIBUTES = {
        "onclick",
        "ondblclick",
        "onmousedown",
        "onmouseup",
        "onmouseover",
        "onmousemove",
        "onmouseout",
        "onfocus",
        "onblur",
        "onkeypress",
        "onkeydown",
        "onkeyup",
        "onsubmit",
        "onreset",
        "onselect",
        "onchange",
        "onload",
        "onunload",
    }

    # Inline elements: the only content a <p> may have (HTML 4.0, %inline)
    INLINE_ELEMENTS = {
        "b", "big", "i", "s", "small", "tt", "u", "strong", "em", "dfn", "code",
        "samp", "kbd", "var", "cite", "abbr", "acronym", "sub", "sup", "span", "bdo",
        "a", "img", "br",
    }

    class XHTMLValidator(HTMLParser):
        def __init__(self):
            super().__init__()
            self.errors = []
            self.has_content = False
            self.in_div = False
            self.div_count = 0
            self.open_tags: list[str] = []

        def handle_starttag(self, tag, attrs):
            self._check_start(tag, attrs)
            self.open_tags.append(tag.lower())

        def _check_start(self, tag, attrs):
            if "p" in self.open_tags and tag.lower() not in HtmlChecks.INLINE_ELEMENTS:
                self.errors.append(f"Element '{tag}' is not allowed inside a 'p'")
            # Check if this is the root div
            if tag == "div":
                self.div_count += 1
                if self.div_count == 1:
                    self.in_div = True
                    # Check for required xmlns attribute
                    xmlns_found = False
                    for attr_name, attr_value in attrs:
                        if (
                            attr_name == "xmlns"
                            and attr_value == "http://www.w3.org/1999/xhtml"
                        ):
                            xmlns_found = True
                        elif attr_name.lower() in HtmlChecks.EVENT_ATTRIBUTES:
                            self.errors.append(
                                f"Event attribute '{attr_name}' is not allowed"
                            )
                    if not xmlns_found and self.div_count == 1:
                        self.errors.append(
                            "Root div element must have xmlns='http://www.w3.org/1999/xhtml'"
                        )

            # Check if element is allowed
            if tag.lower() not in HtmlChecks.ALLOWED_ELEMENTS:
                if tag.lower() in HtmlChecks.FORBIDDEN_ELEMENTS:
                    self.errors.append(f"Forbidden element '{tag}' found")
                else:
                    self.errors.append(f"Element '{tag}' is not in the allowed set")

            # Check attributes for event handlers and external references
            for attr_name, attr_value in attrs:
                attr_lower = attr_name.lower()

                # Check for event attributes
                if attr_lower in HtmlChecks.EVENT_ATTRIBUTES:
                    self.errors.append(
                        f"Event attribute '{attr_name}' is not allowed on '{tag}'"
                    )

                # Check for external stylesheet references
                if (
                    tag.lower() == "link"
                    and attr_value
                    and attr_lower == "rel"
                    and "stylesheet" in attr_value.lower()
                ):
                    self.errors.append("External stylesheet references are not allowed")

                # Check for external script sources
                if tag.lower() == "script" and attr_lower == "src":
                    self.errors.append("External script references are not allowed")

        def handle_endtag(self, tag):
            tag_name = tag.lower()
            if tag_name in self.open_tags:
                index = len(self.open_tags) - 1 - self.open_tags[::-1].index(tag_name)
                del self.open_tags[index:]
            if tag == "div":
                self.div_count -= 1
                if self.div_count == 0:
                    self.in_div = False

        def handle_data(self, data):
            if self.in_div and data.strip():
                self.has_content = True

        def handle_startendtag(self, tag, attrs):
            # Handle self-closing tags like <img/>, <br/>
            if tag == "img" and self.in_div:
                self.has_content = True
            self._check_start(tag, attrs)

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        When invoked on a single xhtml element returns true if the rules around HTML usage are met, and false if they are not.
        On a string (`string`, `markdown`, ...), its contents are checked as the content of a `div`.
        The return value is empty on any other kind of element, or a collection of xhtml elements.

        An xhtml element is an `xhtml` primitive or a plain `str` (`Narrative.div` is one),
        while a string is a FHIR `string` primitive, as resource elements hold.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: A collection containing a single boolean value indicating whether the XHTML content meets the rules.

        Raises:
            FHIRPathException: If the collection is not a single item.
        """
        if len(collection) != 1:
            return FHIRPathCollection()  # Return empty for non-single collections

        from fhircraft.fhir.resources.base.primitives import StringBase, XhtmlBase

        value = collection._items[0].typed_value
        if isinstance(value, StringBase):
            if value.value is None:
                return FHIRPathCollection()
            value = (
                value.value
                if isinstance(value, XhtmlBase)
                # A string is parsed as the content of a div
                else f'<div xmlns="http://www.w3.org/1999/xhtml">{value.value}</div>'
            )
        elif not isinstance(value, str):
            return FHIRPathCollection()  # Return empty for non-string values

        xhtml_content = value.strip()

        if not xhtml_content:
            return FHIRPathCollection([FHIRPathCollectionItem.wrap(False)])

        try:
            # Basic XML well-formedness check
            try:
                ET.fromstring(xhtml_content)
            except ET.ParseError:
                return FHIRPathCollection([FHIRPathCollectionItem.wrap(False)])

            # Check if it starts with a div element
            if not re.match(r"^\s*<div\s", xhtml_content, re.IGNORECASE):
                return FHIRPathCollection([FHIRPathCollectionItem.wrap(False)])

            # Validate HTML structure and content
            validator = self.XHTMLValidator()
            validator.feed(xhtml_content)

            # Check validation results
            if validator.errors:
                return FHIRPathCollection([FHIRPathCollectionItem.wrap(False)])

            # Check if div has non-whitespace content
            if not validator.has_content:
                return FHIRPathCollection([FHIRPathCollectionItem.wrap(False)])

            # Check for HTML entities (not allowed, should use Unicode)
            if re.search(
                r"&(?!#\d+;|#x[0-9a-fA-F]+;|amp;|lt;|gt;|quot;|apos;)", xhtml_content
            ):
                return FHIRPathCollection([FHIRPathCollectionItem.wrap(False)])

            return FHIRPathCollection([FHIRPathCollectionItem.wrap(True)])

        except Exception:
            return FHIRPathCollection([FHIRPathCollectionItem.wrap(False)])


class ElementDefinition(FHIRPathFunction):
    """
    A representation of the FHIRPath [`elementDefinition()`](https://www.hl7.org/fhir/fhirpath.html) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the FHIR element definition information for each element in the input collection. If the input collection is empty, the return value will be empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        raise NotImplementedError(
            "Evaluation of the FHIRPath elementDefinition() function is not supported."
        )


class Slice(FHIRPathFunction):
    """
    A representation of the FHIRPath [`slice()`](https://www.hl7.org/fhir/fhirpath.html) function.

    Attributes:
        structure (str): The structure definition URL or name.
        name (str): The name of the slice.
    """

    def __init__(self, structure: str | Literal, name: str | Literal):
        if isinstance(structure, Literal):
            structure = structure.value
        if not isinstance(structure, str):
            raise FHIRPathException("Slice() argument must be a string.")
        self.structure = structure
        if isinstance(name, Literal):
            name = name.value
        if not isinstance(name, str):
            raise FHIRPathException("Slice() argument must be a string.")
        self.name = name

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the given slice as defined in the given structure definition. The structure
        argument is a uri that resolves to the structure definition, and the name must be the
        name of a slice within that structure definition. If the structure cannot be resolved,
        or the name of the slice within the resolved structure is not present, or those parameters
        are empty, and empty value is returned.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        warnings.warn(
            "Evaluation of the FHIRPath slice() function is not supported. Returning an empty collection.",
            FHIRPathWarning,
        )
        return FHIRPathCollection()


class CheckModifiers(FHIRPathFunction):
    """
    A representation of the FHIRPath [`checkModifiers()`](https://www.hl7.org/fhir/fhirpath.html) function.

    Attributes:
        modifier (str): The modifier to check for.
    """

    def __init__(self, modifier: str | Literal):
        if isinstance(modifier, Literal):
            modifier = modifier.value
        if not isinstance(modifier, str):
            raise FHIRPathException("checkModifiers() argument must be a string.")
        self.modifier = modifier

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        For each element in the input collection, verifies that there are no modifying extensions defined other than the ones given by the modifier argument (comma-separated string). If the check passes, the input collection is returned. Otherwise, an error is thrown, including if modifier is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        raise NotImplementedError(
            "Evaluation of the FHIRPath checkModifiers() function is not supported."
        )


class ConformsTo(FHIRPathFunction):
    """
    A representation of the FHIRPath [`conformsTo()`](https://www.hl7.org/fhir/fhirpath.html) function.

    Attributes:
        structure (str): The structure canonical URL.
    """

    def __init__(self, structure: str | Literal):
        if isinstance(structure, Literal):
            structure = structure.value
        if not isinstance(structure, str):
            raise FHIRPathException("conformsTo() argument must be a string.")
        self.structure = structure

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns `true` if the single input element conforms to the profile specified by the `structure` argument, and false otherwise. If the input is empty, the result is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathEvaluationError: If the input has more than one item, the `%fhirRelease`
                environment variable is not set, or the structure cannot be resolved to a profile.
        """
        if not collection:
            return FHIRPathCollection()
        if len(collection) > 1:
            raise FHIRPathEvaluationError(
                "conformsTo() requires a singleton input, "
                f"but the input has {len(collection)} items."
            )
        fhir_release = environment.get("%fhirRelease", None)
        if isinstance(fhir_release, FHIRPathCollectionItem):
            fhir_release = fhir_release
        if not fhir_release or not isinstance(fhir_release, str):
            raise FHIRPathEvaluationError(
                "The %fhirRelease environment variable is required for evaluating conformsTo()."
            )
        model = get_fhir_type_by_url(
            self.structure, release=fhir_release, fail_if_not_found=False
        )
        if model is None:
            raise FHIRPathEvaluationError(
                f"conformsTo() could not resolve the structure '{self.structure}' to a "
                f"FHIR {fhir_release} profile. Only core structures are supported."
            )
        try:
            model.model_validate(collection[0])
        except ValidationError:
            return FHIRPathCollection([FHIRPathCollectionItem.wrap(False)])
        return FHIRPathCollection([FHIRPathCollectionItem.wrap(True)])


class MemberOf(FHIRPathFunction):
    """
    A representation of the FHIRPath [`memberOf()`](https://www.hl7.org/fhir/fhirpath.html) function.

    Attributes:
        valueset (str): The valueset canonical URL.
    """

    def __init__(self, valueset: str | Literal):
        if isinstance(valueset, Literal):
            valueset = valueset.value
        if not isinstance(valueset, str):
            raise FHIRPathException("memberOf() argument must be a string.")
        self.valueset = valueset

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        When invoked on a single code-valued element, returns true if the code is a member of the given valueset.
        When invoked on a single concept-valued element, returns true if any code in the concept is a member of
        the given valueset. When invoked on a single string, returns true if the string is equal to a code
        in the valueset, so long as the valueset only contains one codesystem. If the valueset in this case contains more than one codesystem, the return value is empty.

        If the valueset cannot be resolved as a uri to a value set, or the input is empty or has more than one value,
        the return value is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        from fhircraft.fhir.resources.datatypes import utils as type_utils

        if len(collection) != 1:
            return FHIRPathCollection()
        service = _get_terminology_service(environment)
        if service is None:
            return FHIRPathCollection()
        release = environment.get(f"%fhirRelease", None)
        if not release or not isinstance(release, str):
            raise FHIRPathEvaluationError(
                "The %fhirRelease environment variable is required for evaluating memberOf()."
            )
        codeable = collection[0]
        if isinstance(codeable, str):
            code = codeable
            system, version = None, None
        elif type_utils.is_fhir_complex_type(codeable, "Coding", release):
            code = codeable.code
            system = codeable.system
            version = codeable.version
        elif type_utils.is_fhir_complex_type(codeable, "CodeableConcept", release):
            if len(codeable.coding) == 0:
                return FHIRPathCollection()
            code = codeable.coding[0].code
            system = codeable.coding[0].system
            version = codeable.coding[0].version
        else:
            return FHIRPathCollection()
        try:
            result = service.validate_valueset_code(
                url=self.valueset, code=code, system=system, version=version
            )
        except Exception as e:
            warnings.warn(
                f"Error during terminology service call in memberOf() function: {e}. Skipping evaluation of memberOf().",
                FHIRPathWarning,
            )
            return FHIRPathCollection()
        if result is None:
            return FHIRPathCollection()
        return FHIRPathCollection([FHIRPathCollectionItem.wrap(bool(result))])


def _evaluate_subsumtion(code, collection, environment, invert=False):
    """
    Helper function to evaluate subsumption relationships for both subsumes() and subsumedBy() functions.
    """
    from fhircraft.fhir.resources.datatypes import utils as type_utils

    if len(collection) != 1:
        return FHIRPathCollection()
    service = _get_terminology_service(environment)
    if service is None:
        return FHIRPathCollection()
    release = environment.get("%fhirRelease", None)
    if not release or not isinstance(release, str):
        raise FHIRPathEvaluationError(
            f"The %fhirRelease environment variable is required for evaluating {'subsumes()' if not invert else 'subsumedBy()'}."
        )
    given = FHIRPathFunction._evaluate_argument(code, collection, environment)
    if len(given) != 1:
        return FHIRPathCollection()
    given = given[0]
    if type_utils.is_fhir_complex_type(given, "Coding", release):
        codingsB = [given]
    elif type_utils.is_fhir_complex_type(given, "CodeableConcept", release):
        if len(given.coding) == 0:
            raise FHIRPathException(
                f"The code argument to {'subsumes()' if not invert else 'subsumedBy()'} cannot be an empty CodeableConcept."
            )
        codingsB = given.coding
    else:
        raise FHIRPathException(
            f"The code argument to {'subsumes()' if not invert else 'subsumedBy()'} must be a Coding or CodeableConcept."
        )

    source = collection[0]
    if type_utils.is_fhir_complex_type(source, "CodeableConcept", release):
        if len(source.coding) == 0:
            raise FHIRPathException(
                f"The source collection in {'subsumes()' if not invert else 'subsumedBy()'} cannot be an empty CodeableConcept."
            )
        codingsA = source.coding
    elif type_utils.is_fhir_complex_type(source, "Coding", release):
        codingsA = [source]
    else:
        return FHIRPathCollection()
    for codingA in codingsA:
        for codingB in codingsB:
            if codingA.system != codingB.system:
                raise FHIRPathException(
                    f"Subsumption across different code systems is not a valid operation. Attempting to subsume between code systems '{codingA.system}' and '{codingB.system}'."
                )
            try:
                result = service.codesystem_subsumes(
                    codeA=codingA if not invert else codingB,
                    codeB=codingB if not invert else codingA,
                    system=codingA.system,
                    version=codingA.version,
                )
            except Exception as e:
                warnings.warn(
                    f"Error during terminology service call in {'subsumes()' if not invert else 'subsumedBy()'} function: {e}. Skipping evaluation of {'subsumes()' if not invert else 'subsumedBy()'}.",
                    FHIRPathWarning,
                )
                return FHIRPathCollection()
            if result is None:
                return FHIRPathCollection()
            if result is True:
                return FHIRPathCollection([FHIRPathCollectionItem.wrap(bool(True))])
    return FHIRPathCollection([FHIRPathCollectionItem.wrap(bool(False))])


class Subsumes(FHIRPathFunction):
    """
    A representation of the FHIRPath [`subsumes()`](https://www.hl7.org/fhir/fhirpath.html) function.

    Attributes:
        code (FHIRPathNode): The code to check for subsumption.
    """

    def __init__(self, code: FHIRPathNode):
        if not isinstance(code, FHIRPathNode):
            raise FHIRPathException("subsumes() argument must be a FHIRPath instance.")
        self.code = code

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        When invoked on a Coding-valued element and the given code is Coding-valued, returns true if the source code is equivalent to the given code, or if the source code subsumes the given code (i.e. the source code is an ancestor of the given code in a subsumption hierarchy), and false otherwise.

        If the Codings are from different code systems, the relationships between the code systems must be well-defined or the return value is an empty value.

        When the source or given elements are CodeableConcepts, returns true if any Coding in the source or given elements is equivalent to or subsumes the given code.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        return _evaluate_subsumtion(
            code=self.code,
            collection=collection,
            environment=environment,
            invert=False,
        )


class SubsumedBy(FHIRPathFunction):
    """
    A representation of the FHIRPath [`subsumedBy()`](https://www.hl7.org/fhir/fhirpath.html) function.

    Attributes:
        code (FHIRPathNode): The code to check for subsumption.
    """

    def __init__(self, code: FHIRPathNode):
        if not isinstance(code, FHIRPathNode):
            raise FHIRPathException(
                "subsumedBy() argument must be a FHIRPath instance."
            )
        self.code = code

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        When invoked on a Coding-valued element and the given code is Coding-valued, returns true if the source code is equivalent to the given code, or if the source code is subsumed by the given code (i.e. the given code is an ancestor of the source code in a subsumption hierarchy), and false otherwise.

        If the Codings are from different code systems, the relationships between the code systems must be well-defined or a run-time error is thrown.

        When the source or given elements are CodeableConcepts, returns true if any Coding in the source or given elements is equivalent to or subsumed by the given code.

        If either the input or the code parameter are not single value collections, the return value is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        return _evaluate_subsumtion(
            code=self.code,
            collection=collection,
            environment=environment,
            invert=True,
        )


class Comparable(FHIRPathFunction):
    """
    A representation of the FHIRPath [`comparable()`](https://www.hl7.org/fhir/fhirpath.html) function.

    Attributes:
        quantity (Quantity | FHIRPathNode): The quantity to check for comparability or a FHIRPath that resolves to a Quantity.
    """

    def __init__(self, quantity: Quantity | FHIRPathNode):
        if isinstance(quantity, Quantity):
            quantity = Literal(quantity)
        if not isinstance(quantity, FHIRPathNode):
            raise FHIRPathException(
                "comparable() argument must be a FHIRPath Quantity or valid FHIRPath."
            )
        self.quantity = quantity

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        This function returns `true` if the engine executing the FHIRPath statement can compare
        the singleton Quantity with the singleton other Quantity and determine their relationship
        to each other. Comparable means that both have values and that the code and system for
        the units are the same (irrespective of system) or both have code + system, system is
        recognized by the FHIRPath implementation and the codes are comparable within that code system. E.g. days and hours or inches and cm.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        argument = self._evaluate_argument(self.quantity, collection, environment)
        if len(collection) > 1 or len(argument) > 1:
            raise FHIRPathEvaluationError(
                "comparable() requires a singleton input and a singleton argument."
            )
        if (
            not collection
            or not argument
            or collection[0] is None
            or argument[0] is None
        ):
            return FHIRPathCollection()
        # Quantities are taken as the comparison operators take them, so that
        # comparable() is true exactly when those can order the quantities.
        input_quantity = self._as_quantity(collection[0], "input")
        other_quantity = self._as_quantity(argument[0], "argument")
        return FHIRPathCollection.wrap(input_quantity.is_comparable_with(other_quantity))

    @staticmethod
    def _as_quantity(value: Any, role: str) -> Quantity:
        try:
            quantity = validate_fhirpath_parameter(
                value, (Quantity,), allow_unit_text=True
            )
        except FHIRPathTypeError as error:
            raise FHIRPathTypeError(
                f"comparable() {role} must be a Quantity, got {type(value).__name__}."
            ) from error
        assert isinstance(quantity, Quantity)
        return quantity
