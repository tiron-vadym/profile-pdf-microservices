import pytest_asyncio
import pytest
from httpx import AsyncClient, ASGITransport

from ..db.base import Base
from ..db.session import engine
from ..main import app


@pytest_asyncio.fixture(scope="function")
async def prepare_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

@pytest.mark.asyncio
async def test_register(prepare_db):
    transport = ASGITransport(app=app)

    async with AsyncClient(
        transport=transport,
        base_url="http://testserver"
    ) as ac:
        response = await ac.post(
            "/auth/register",
            json={
                "name": "John",
                "surname": "Doe",
                "email": "john@example.com",
                "date_of_birth": "1990-01-01",
                "password": "12345678"
            },
        )

    assert response.status_code == 201
    assert "access_token" in response.json()
