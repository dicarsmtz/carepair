from typing import Annotated
from fastapi import Request, Depends

from sqlalchemy.ext.asyncio import AsyncSession


def get_db(request: Request) -> AsyncSession:
  return request.state.db

DbSession = Annotated[AsyncSession, Depends(get_db)]
