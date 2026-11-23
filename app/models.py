from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey,
    UniqueConstraint,
    CheckConstraint
)
from sqlalchemy.orm import relationship

from app.database import Base


class Designer(Base):
    __tablename__ = "designers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)

    print_models = relationship(
        "PrintModel",
        back_populates="designer"
    )


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(Text)

    print_models = relationship(
        "PrintModel",
        back_populates="category"
    )


class Material(Base):
    __tablename__ = "materials"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(Text)

    print_models = relationship(
        "PrintModelMaterial",
        back_populates="material"
    )


class PrintModel(Base):
    __tablename__ = "print_models"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    instructions = Column(Text, nullable=False)
    print_time = Column(Integer, nullable=False)
    copies = Column(Integer, nullable=False)
    difficulty = Column(String, nullable=False)

    designer_id = Column(
        Integer,
        ForeignKey("designers.id", ondelete="RESTRICT"),
        nullable=False
    )

    category_id = Column(
        Integer,
        ForeignKey("categories.id", ondelete="SET NULL"),
        nullable=True
    )

    designer = relationship(
        "Designer",
        back_populates="print_models"
    )

    category = relationship(
        "Category",
        back_populates="print_models"
    )

    materials = relationship(
        "PrintModelMaterial",
        back_populates="print_model",
        cascade="all, delete-orphan"
    )


class PrintModelMaterial(Base):
    __tablename__ = "print_model_materials"

    __table_args__ = (
        UniqueConstraint(
            "print_model_id",
            "material_id",
            name="uq_print_model_material"
        ),
        CheckConstraint(
            "quantity > 0",
            name="ck_material_quantity_positive"
        ),
        CheckConstraint(
            "unit IN ('g', 'm', 'ml')",
            name="ck_material_unit_valid"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    print_model_id = Column(
        Integer,
        ForeignKey("print_models.id", ondelete="CASCADE"),
        nullable=False
    )

    material_id = Column(
        Integer,
        ForeignKey("materials.id", ondelete="RESTRICT"),
        nullable=False
    )

    quantity = Column(Integer, nullable=False)
    unit = Column(String, nullable=False)

    print_model = relationship(
        "PrintModel",
        back_populates="materials"
    )

    material = relationship(
        "Material",
        back_populates="print_models"
    )