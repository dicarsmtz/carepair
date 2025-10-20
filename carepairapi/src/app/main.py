from contextlib import asynccontextmanager
import sys
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api import router as apirouter
from .database import database_engine
from .core import settings
from .middlewares import DatabaseSessionMiddleware, ExceptionHandler


@asynccontextmanager
async def lifespan(app: FastAPI):
  sys.stdout.flush()
  await database_engine.dispose(close=False)
  yield
  await database_engine.dispose()

app = FastAPI(lifespan=lifespan)


app.include_router(apirouter, prefix='/api', tags=['api'])

app.add_middleware(CORSMiddleware, allow_origins=['http://localhost:5173'], allow_credentials=True, allow_methods=['*'], allow_headers=['*'])
app.add_middleware(DatabaseSessionMiddleware)
app.add_middleware(ExceptionHandler)