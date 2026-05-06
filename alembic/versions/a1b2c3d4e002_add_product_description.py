"""add product description not null

Revision ID: a1b2c3d4e002
Revises: a1b2c3d4e001
Create Date: 2026-05-05

"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "a1b2c3d4e002"
down_revision: Union[str, Sequence[str], None] = "a1b2c3d4e001"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "products",
        sa.Column(
            "description",
            sa.String(length=2000),
            nullable=False,
            server_default="",
        ),
    )
    op.alter_column("products", "description", server_default=None)


def downgrade() -> None:
    op.drop_column("products", "description")
