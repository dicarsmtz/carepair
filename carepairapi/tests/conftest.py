import os

import pytest_asyncio
import pytest

from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.ext.asyncio import async_sessionmaker
from app.main import app
from app.dependencies import get_db, get_current_user
from app.models import RepairOrder, BaseModel

DATABASE_URL_TEST = "sqlite+aiosqlite:///:memory:"

@pytest_asyncio.fixture
async def test_db_engine():
    engine = create_async_engine(DATABASE_URL_TEST, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(BaseModel.metadata.create_all)
    yield engine
    async with engine.begin() as conn:
        await conn.run_sync(BaseModel.metadata.drop_all)
    await engine.dispose()

@pytest_asyncio.fixture
async def test_db_session(test_db_engine):
    async_session = async_sessionmaker(
        test_db_engine, class_=AsyncSession, expire_on_commit=False
    )
    async with async_session() as session:
        yield session

@pytest_asyncio.fixture
async def override_get_db(test_db_session):
    async def _override_get_db():
        yield test_db_session
    return _override_get_db

@pytest_asyncio.fixture
async def mock_current_user():
    return {"id": 1, "email": "testuser@testuse.com"}

@pytest_asyncio.fixture
async def client(override_get_db, mock_current_user):
    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_current_user] = lambda: mock_current_user
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test/api") as ac:
        yield ac

    app.dependency_overrides.clear()

@pytest_asyncio.fixture
async def seed_repair_orders(test_db_session):
    orders = [
        RepairOrder(vehicle_id="ABC123", estimated_hours=4),
        RepairOrder(vehicle_id="XYZ789", estimated_hours=2),
        RepairOrder(vehicle_id="XYZ456", estimated_hours=3),
    ]
    test_db_session.add_all(orders)
    await test_db_session.commit()
    return orders
