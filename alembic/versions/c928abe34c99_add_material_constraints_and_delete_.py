"""Add material constraints and delete rules

Revision ID: c928abe34c99
Revises: 471f02893907
"""

from alembic import op


revision = "c928abe34c99"
down_revision = "471f02893907"
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table("print_model_materials") as batch_op:
        batch_op.create_unique_constraint(
            "uq_print_model_material",
            ["print_model_id", "material_id"]
        )


def downgrade():
    with op.batch_alter_table("print_model_materials") as batch_op:
        batch_op.drop_constraint(
            "uq_print_model_material",
            type_="unique"
        )