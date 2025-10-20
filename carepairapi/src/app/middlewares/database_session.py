import logging
from typing import TYPE_CHECKING

from starlette.requests import Request
from starlette.middleware.base import BaseHTTPMiddleware

from app.database import Session


logger = logging.getLogger(__name__)

class DatabaseSessionMiddleware(BaseHTTPMiddleware):
  async def _execute_request(self, request: Request, call_next):
    session = Session()
    request.state.db = session

    response = await call_next(request)

    if hasattr(request.state, 'db') and request.state.db.is_active:
      await request.state.db.commit()

    return response

  async def _handle_request_exception(self, request: Request, e: Exception):
    try:
      if hasattr(request.state, 'db') and request.state.db.is_active:
        await request.state.db.rollback()
    except Exception as rollback_error:
      logger.error(f'Error during rollback: {rollback_error}')
    raise e from None

  async def _terminate_request_session(self, request: Request):
    if hasattr(request.state, 'db'):
      try:
        await request.state.db.close()
      except Exception as close_error:
        logger.error(f'Error closing database session: {close_error}')

  async def dispatch(self, request: Request, call_next):
    try:
      return await self._execute_request(request, call_next)
    except Exception as e:
      await self._handle_request_exception(request, e)
    finally:
      await self._terminate_request_session(request)
