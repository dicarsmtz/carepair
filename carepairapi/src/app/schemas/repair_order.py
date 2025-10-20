from decimal import Decimal
from pydantic import BaseModel, Field, ConfigDict

from app.models import RepairOrderStatus


class _BaseRepairOrderSchema(BaseModel):
  vehicle_id: str = Field(min_length=1)
  status: RepairOrderStatus = RepairOrderStatus.PENDING
  estimated_hours: Decimal = Field(gt=0, le=999.99)
  description: str | None = None


class RepairOrderSchema(_BaseRepairOrderSchema):
  model_config = ConfigDict(from_attributes=True)
  id: int

class RepairOrderCreateSchema(_BaseRepairOrderSchema):
  pass

class RepairOrderQueryListSchema(BaseModel):
  page: int = Field(gt=0)
  limit: int = Field(gt=0, le=100)
  vehicle_id: str | None = None
  status: RepairOrderStatus | None = None