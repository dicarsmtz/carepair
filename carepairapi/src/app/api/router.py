from fastapi import APIRouter

from .repair_orders import repair_orders_router
from .healthcheck import healthrouter
from .auth import authrouter


router = APIRouter()

router.include_router(
  repair_orders_router,
  prefix='/repair-orders',
  tags=['repair-orders']
)

router.include_router(
  authrouter,
  prefix='/auth',
  tags=['auth']
)

router.include_router(
  healthrouter,
  prefix='/health',
  tags=['health']
)