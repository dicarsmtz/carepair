from typing import Final

from sqlalchemy import URL
from sqlalchemy.ext.asyncio import (
  AsyncEngine,
  AsyncSession,
  create_async_engine,
  async_sessionmaker
)

from app.core import Environment, settings


__all__ = ('Session', 'database_engine')

def _make_engine_url() -> URL:

  return URL.create(
    drivername=settings.database.driver,
    username=settings.database.username,
    password=settings.database.password,
    host=settings.database.host,
    port=settings.database.port,
    database=settings.database.name,
  )

def _make_engine_params() -> dict:
  params = {
    'echo': False,
    'hide_parameters': True,
  }

  if settings.env in {Environment.LOCAL}:
    params['echo'] = True
    params['hide_parameters'] = False

  return params

# Allows to get database generated values without committing (e.g. entities with auto-increment IDs)
async def commit_local(self, instance: any) -> any:
  await self.flush()
  await self.refresh(instance)
  return instance

AsyncSession.commit_local = commit_local

database_engine: Final[AsyncEngine] = create_async_engine(_make_engine_url(), **_make_engine_params())
Session: async_sessionmaker[AsyncSession] = async_sessionmaker(bind=database_engine)
