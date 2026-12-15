from pydantic import BaseModel, Field


class TypeInfo(BaseModel):
    """
    Represents type information for FHIRPath type specifiers.

    Attributes:
        name (str): The name of the type.
    """

    name: str = Field(
        description="The name of the type.",
    )
    base_type: str = Field(
        description="The base type of the type.",
        alias="baseType",
    )


class SimpleTypeInfo(TypeInfo):
    """
    Represents simple type information for FHIRPath type specifiers.

    Attributes:
        name (str): The name of the type.
        baseType (str): The base type of the type.
    """

    namespace: str = Field(
        description="The namespace of the type.",
        alias="namespace",
    )


class ClassInfo(TypeInfo):
    """
    Represents class type information for FHIRPath type specifiers.

    Attributes:
        name (str): The name of the type.
        baseType (str): The base type of the type.
    """

    pass
