"""The reflection structures the FHIRPath [`type()`](https://hl7.org/fhirpath/#reflection) function returns."""

from pydantic import BaseModel, ConfigDict, Field

__all__ = [
    "TypeInfo",
    "SimpleTypeInfo",
    "ClassInfo",
]


class TypeInfo(BaseModel):
    """
    Type information about a FHIRPath value.

    Its elements are navigated like those of any other value (`type().baseType`).

    Attributes:
        base_type (str): Qualified name of the base type (FHIRPath element `baseType`), e.g. `'System.Any'`.
    """

    model_config = ConfigDict(frozen=True, populate_by_name=True)

    base_type: str = Field(
        alias="baseType",
        description="Qualified name of the base type of the type.",
    )


class SimpleTypeInfo(TypeInfo):
    """
    Type information about a primitive value, such as `System.Integer` or `FHIR.boolean`.

    Attributes:
        namespace (str): The namespace (model) of the type, `'System'` or `'FHIR'`.
        name (str): The name of the type within its namespace.
        base_type (str): Qualified name of the base type (FHIRPath element `baseType`).
    """

    namespace: str = Field(description="The namespace (model) of the type.")
    name: str = Field(description="The name of the type within its namespace.")


class ClassInfo(TypeInfo):
    """
    Type information about a value of a complex type or a resource, such as `FHIR.Patient`.

    Attributes:
        namespace (str): The namespace (model) of the type, `'FHIR'`.
        name (str): The name of the type within its namespace.
        base_type (str): Qualified name of the base type (FHIRPath element `baseType`).
    """

    namespace: str = Field(description="The namespace (model) of the type.")
    name: str = Field(description="The name of the type within its namespace.")
