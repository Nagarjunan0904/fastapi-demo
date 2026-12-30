"""add content column to post table

Revision ID: 0e2d7e5bdc22
Revises: 155799a16de7
Create Date: 2026-12-29 20:38:08.495869

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0e2d7e5bdc22'
down_revision: Union[str, Sequence[str], None] = '155799a16de7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade():
    op.drop_column('posts', 'content')
    pass
