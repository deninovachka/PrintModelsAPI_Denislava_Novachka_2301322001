from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


# -------------------------
# DESIGNERS
# -------------------------

class DesignerBase(BaseModel):
    name: str
    email: EmailStr

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        return value.strip()


class DesignerCreate(DesignerBase):
    pass


class DesignerUpdate(BaseModel):
    name: str
    email: EmailStr

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        return value.strip()


class DesignerResponse(DesignerBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


# -------------------------
# CATEGORIES
# -------------------------

class CategoryBase(BaseModel):
    name: str
    description: str | None = None

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not value.strip():
            raise ValueError("Category name cannot be empty.")
        return value.strip()


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(CategoryBase):
    pass


class CategoryResponse(CategoryBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


# -------------------------
# MATERIALS
# -------------------------

class MaterialBase(BaseModel):
    name: str
    description: str | None = None

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not value.strip():
            raise ValueError("Material name cannot be empty.")
        return value.strip()


class MaterialCreate(MaterialBase):
    pass


class MaterialUpdate(MaterialBase):
    pass


class MaterialResponse(MaterialBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


# -------------------------
# PRINT MODEL MATERIALS
# -------------------------

class PrintModelMaterialBase(BaseModel):
    material_id: int
    quantity: int = Field(gt=0)
    unit: Literal["g", "m", "ml"]


class PrintModelMaterialCreate(PrintModelMaterialBase):
    pass


class PrintModelMaterialUpdate(BaseModel):
    quantity: int = Field(gt=0)
    unit: Literal["g", "m", "ml"]


class PrintModelMaterialResponse(BaseModel):
    id: int
    material_id: int
    quantity: int
    unit: Literal["g", "m", "ml"]
    material: MaterialResponse

    model_config = ConfigDict(from_attributes=True)


# -------------------------
# PRINT MODELS
# -------------------------

class PrintModelBase(BaseModel):
    title: str
    instructions: str
    print_time: int = Field(gt=0)
    copies: int = Field(gt=0, le=51)
    difficulty: Literal["easy", "medium", "hard"]
    designer_id: int
    category_id: int | None = None

    @field_validator("title", "instructions")
    @classmethod
    def validate_text(cls, value):
        if not value.strip():
            raise ValueError("Text cannot be empty.")
        return value.strip()


class PrintModelCreate(PrintModelBase):
    pass


class PrintModelUpdate(PrintModelBase):
    pass


class PrintModelResponse(PrintModelBase):
    id: int
    materials: list[PrintModelMaterialResponse] = []

    model_config = ConfigDict(from_attributes=True)