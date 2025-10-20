"""create repair orders table

Revision ID: 60b8e124f492
Revises:
Create Date: 2025-10-20 16:56:25.336863

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

from app.models import RepairOrderStatus


# revision identifiers, used by Alembic.
revision: str = '60b8e124f492'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    current_sql_datetime = sa.sql.func.now

    op.create_table(
        'repair_orders',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('vehicle_id', sa.String, nullable=False, index=True),
        sa.Column('status', sa.Enum(RepairOrderStatus), nullable=False, default=RepairOrderStatus.PENDING.value),
        sa.Column('estimated_hours', sa.Numeric(5, 2), nullable=False),
        sa.Column('description', sa.Text, nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=current_sql_datetime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=current_sql_datetime(), onupdate=current_sql_datetime(), nullable=False),
    )


def downgrade() -> None:
    op.drop_table('repair_orders')
