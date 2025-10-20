from typing import Annotated, Any

from fastapi import APIRouter, Query, Depends

from sqlalchemy import select

from app.models import RepairOrder
from app.schemas import RepairOrderCreateSchema, RepairOrderQueryListSchema, RepairOrderSchema
from app.dependencies import DbSession, get_current_user


repair_orders_router = APIRouter(dependencies=[Depends(get_current_user)])

@repair_orders_router.post('/')
async def create_repair_order(payload: RepairOrderCreateSchema, db: DbSession) -> dict:
  repair_order = RepairOrder(**payload.model_dump())
  db.add(repair_order)
  await db.commit_local(repair_order)
  return {'id': repair_order.id}

@repair_orders_router.get('/')
async def list_repair_orders(query: Annotated[RepairOrderQueryListSchema, Query()], db: DbSession) -> list[RepairOrderSchema]:
  stmt = select(RepairOrder).order_by(RepairOrder.id)

  if query.vehicle_id:
    stmt = stmt.where(RepairOrder.vehicle_id.contains(query.vehicle_id))

  if query.status:
    stmt = stmt.where(RepairOrder.status == query.status)

  result = await db.scalars(stmt)
  return result.all()