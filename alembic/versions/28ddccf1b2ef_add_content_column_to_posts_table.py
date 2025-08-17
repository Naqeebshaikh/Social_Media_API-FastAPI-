"""add content column to posts table

Revision ID: 28ddccf1b2ef
Revises: 1434046bf429
Create Date: 2025-08-16 10:26:52.673464

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '28ddccf1b2ef'
down_revision: Union[str, Sequence[str], None] = '1434046bf429'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts',sa.Column('content',sa.String(),nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts','content')
    pass
