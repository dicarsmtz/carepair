import pytest

@pytest.mark.asyncio
async def test_create_repair_order(client):
    payload = {"vehicle_id": "CAR001", "estimated_hours": 3}
    response = await client.post("/repair-orders/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "id" in data

@pytest.mark.asyncio
async def test_list_all_repair_orders(client, seed_repair_orders):
    response = await client.get("/repair-orders/?page=1&limit=10")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 3

@pytest.mark.asyncio
async def test_filter_by_vehicle_id(client, seed_repair_orders):
    response = await client.get("/repair-orders/?page=1&limit=10&vehicle_id=XYZ")
    assert response.status_code == 200
    data = response.json()

    print(f"Response structure: {data}")

    assert all("XYZ" in order["vehicle_id"] for order in data)
    assert len(data) == 2  # XYZ789 and XYZ456
