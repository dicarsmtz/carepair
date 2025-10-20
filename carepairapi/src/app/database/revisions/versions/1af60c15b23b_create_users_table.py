"""create users table

Revision ID: 1af60c15b23b
Revises: 60b8e124f492
Create Date: 2025-10-20 21:50:22.101375

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1af60c15b23b'
down_revision: Union[str, Sequence[str], None] = '60b8e124f492'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
     op.create_table(
        'users',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('first_name', sa.String(100), nullable=False),
        sa.Column('last_name', sa.String(100), nullable=False),
        sa.Column('email', sa.String(), unique=True, nullable=False),
        sa.Column('password', sa.String(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.sql.func.now(), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.sql.func.now(), onupdate=sa.sql.func.now(), nullable=False),
    )


def downgrade() -> None:
   op.drop_table('users')
