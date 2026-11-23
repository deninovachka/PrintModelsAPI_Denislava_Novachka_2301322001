"""add difficulty to print models

Revision ID: 471f02893907
Revises: 871ddf8db814
"""

from alembic import op
import sqlalchemy as sa


revision = "471f02893907"
down_revision = "871ddf8db814"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "print_models",
        sa.Column("difficulty", sa.String(), nullable=True)
    )


def downgrade():
    op.drop_column("print_models", "difficulty")