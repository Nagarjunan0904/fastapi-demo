"""add User Table

Revision ID: 0517a19cfbbf
Revises: 0e2d7e5bdc22
Create Date: 2026-12-29 20:43:53.974122

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0517a19cfbbf'
down_revision: Union[str, Sequence[str], None] = '0e2d7e5bdc22'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table('users',
                    sa.Column('id', sa.Integer, nullable=False),
                    sa.Column('email', sa.String(), nullable=False),
                    sa.Column('password', sa.String(), nullable=False),
                    sa.Column('created_at', sa.TIMESTAMP(timezone=True),
                              server_default=sa.text('now()'), nullable=False),
                    sa.PrimaryKeyConstraint('id'),
                    sa.UniqueConstraint('email')                 
    )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
