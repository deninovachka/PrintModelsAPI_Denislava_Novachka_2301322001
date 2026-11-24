
"""sync database constraints

Revision ID: 75bcaa4eccc4
Revises: c928abe34c99
Create Date: 2026-11-24 22:35:40.292286

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '75bcaa4eccc4'
down_revision: Union[str, Sequence[str], None] = 'c928abe34c99'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


fk_naming_convention = {
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s"
}


def upgrade() -> None:
    with op.batch_alter_table(
        "print_model_materials",
        naming_convention=fk_naming_convention
    ) as batch_op:
        batch_op.drop_constraint(
            "fk_print_model_materials_print_model_id_print_models",
            type_="foreignkey"
        )
        batch_op.drop_constraint(
            "fk_print_model_materials_material_id_materials",
            type_="foreignkey"
        )
        batch_op.create_foreign_key(
            "fk_print_model_materials_print_model_id_print_models",
            "print_models",
            ["print_model_id"],
            ["id"],
            ondelete="CASCADE"
        )
        batch_op.create_foreign_key(
            "fk_print_model_materials_material_id_materials",
            "materials",
            ["material_id"],
            ["id"],
            ondelete="RESTRICT"
        )

    with op.batch_alter_table(
        "print_models",
        naming_convention=fk_naming_convention
    ) as batch_op:
        batch_op.drop_constraint(
            "fk_print_models_designer_id_designers",
            type_="foreignkey"
        )
        batch_op.drop_constraint(
            "fk_print_models_category_id_categories",
            type_="foreignkey"
        )
        batch_op.create_foreign_key(
            "fk_print_models_designer_id_designers",
            "designers",
            ["designer_id"],
            ["id"],
            ondelete="RESTRICT"
        )
        batch_op.create_foreign_key(
            "fk_print_models_category_id_categories",
            "categories",
            ["category_id"],
            ["id"],
            ondelete="SET NULL"
        )
        batch_op.alter_column(
            "difficulty",
            existing_type=sa.String(),
            nullable=False
        )


def downgrade() -> None:
    with op.batch_alter_table(
        "print_models",
        naming_convention=fk_naming_convention
    ) as batch_op:
        batch_op.drop_constraint(
            "fk_print_models_designer_id_designers",
            type_="foreignkey"
        )
        batch_op.drop_constraint(
            "fk_print_models_category_id_categories",
            type_="foreignkey"
        )
        batch_op.create_foreign_key(
            "fk_print_models_designer_id_designers",
            "designers",
            ["designer_id"],
            ["id"]
        )
        batch_op.create_foreign_key(
            "fk_print_models_category_id_categories",
            "categories",
            ["category_id"],
            ["id"]
        )
        batch_op.alter_column(
            "difficulty",
            existing_type=sa.String(),
            nullable=True
        )

    with op.batch_alter_table(
        "print_model_materials",
        naming_convention=fk_naming_convention
    ) as batch_op:
        batch_op.drop_constraint(
            "fk_print_model_materials_print_model_id_print_models",
            type_="foreignkey"
        )
        batch_op.drop_constraint(
            "fk_print_model_materials_material_id_materials",
            type_="foreignkey"
        )
        batch_op.create_foreign_key(
            "fk_print_model_materials_print_model_id_print_models",
            "print_models",
            ["print_model_id"],
            ["id"]
        )
        batch_op.create_foreign_key(
            "fk_print_model_materials_material_id_materials",
            "materials",
            ["material_id"],
            ["id"]
        )
