from decimal import Decimal
from enum import Enum

from sqlalchemy import Numeric
from sqlalchemy.orm import Mapped, mapped_column

from .base_model import BaseModel


class RepairOrderStatus(str, Enum):
  PENDING = 'pending'
  IN_PROGRESS = 'in_progress'
  COMPLETED = 'completed'


class RepairOrder(BaseModel):
  __tablename__ = 'repair_orders'

  vehicle_id:       Mapped[str]               = mapped_column(index=True)
  status:           Mapped[RepairOrderStatus] = mapped_column(default=RepairOrderStatus.PENDING.value)
  estimated_hours:  Mapped[Decimal]           = mapped_column(Numeric(5, 2))
  description:      Mapped[str | None]        = mapped_column()
