"""Add group subgroup count and class session subgroup number.

Revision ID: c90a5d7e2b61
Revises: 56abab7301d7
"""

import sqlalchemy as sa
from alembic import op

revision: str = "c90a5d7e2b61"
down_revision: str = "56abab7301d7"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("groups", sa.Column("count_subgroups", sa.Integer(), nullable=True))
    # Заполняем существующие строки без серверного значения по умолчанию.
    groups = sa.table("groups", sa.column("count_subgroups", sa.Integer()))
    op.execute(groups.update().values(count_subgroups=0))
    op.alter_column("groups", "count_subgroups", existing_type=sa.Integer(), nullable=False)
    op.add_column("class_sessions", sa.Column("subgroup_number", sa.Integer(), nullable=True))


def downgrade() -> None:
    op.drop_column("class_sessions", "subgroup_number")
    op.drop_column("groups", "count_subgroups")
