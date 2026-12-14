from tests.conftest import make_product


def test_register_product_success(client):
    response = make_product(client)
    assert response.status_code == 201
    data = response.json()
    assert data["sku"] == "MILK-001"
    assert data["quantity"] == 50


def test_register_duplicate_sku_rejected(client):
    make_product(client)
    response = make_product(client)
    assert response.status_code == 400
    assert "مسجل مسبقاً" in response.json()["detail"]


def test_temperature_audit_alert(client):
    product_id = make_product(client).json()["id"]
    response = client.post(f"/api/inventory/products/{product_id}/audit",
                           json={"current_temp": 9.5})
    assert response.status_code == 200
    assert response.json()["status"] == "ALERT"


def test_temperature_audit_normal(client):
    product_id = make_product(client).json()["id"]
    response = client.post(f"/api/inventory/products/{product_id}/audit",
                           json={"current_temp": 3.0})
    assert response.json()["status"] == "NORMAL"


def test_spoilage_report_finds_expired(client):
    make_product(client, sku="OLD-001", expiry="2020-01-01T00:00:00")
    make_product(client, sku="NEW-001", expiry="2030-01-01T00:00:00")
    response = client.get("/api/inventory/spoilage-report")
    assert response.status_code == 200
    assert response.json()["expired_count"] == 1


def test_invalid_product_negative_quantity(client):
    response = client.post("/api/inventory/products", json={
        "sku": "BAD-001", "name": "منتج", "category": "عام",
        "quantity": -5, "max_temperature": 4.0,
        "expiry_date": "2030-01-01T00:00:00",
    })
    assert response.status_code == 422
