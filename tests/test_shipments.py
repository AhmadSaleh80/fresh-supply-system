from tests.conftest import make_product


def test_create_and_track_shipment(client):
    product_id = make_product(client, quantity=50).json()["id"]
    response = client.post("/api/shipments/", json={
        "product_id": product_id, "destination": "فرع الرياض", "quantity": 10,
    })
    assert response.status_code == 201
    shipment = response.json()
    assert shipment["status"] == "pending"

    tracked = client.get(f"/api/shipments/{shipment['id']}")
    assert tracked.status_code == 200
    assert tracked.json()["destination"] == "فرع الرياض"

    # الكمية خُصمت من المخزون
    product = client.get(f"/api/inventory/products/{product_id}").json()
    assert product["quantity"] == 40


def test_shipment_status_workflow(client):
    product_id = make_product(client).json()["id"]
    shipment_id = client.post("/api/shipments/", json={
        "product_id": product_id, "destination": "فرع جدة", "quantity": 5,
    }).json()["id"]
    moved = client.patch(f"/api/shipments/{shipment_id}/status",
                         json={"status": "in_transit"})
    assert moved.status_code == 200
    delivered = client.patch(f"/api/shipments/{shipment_id}/status",
                             json={"status": "delivered"})
    assert delivered.json()["status"] == "delivered"


def test_shipment_quantity_exceeds_stock(client):
    product_id = make_product(client, quantity=5).json()["id"]
    response = client.post("/api/shipments/", json={
        "product_id": product_id, "destination": "فرع الدمام", "quantity": 100,
    })
    assert response.status_code == 400


def test_register_login_and_rbac(client):
    registered = client.post("/api/auth/register", json={
        "username": "ahmed", "email": "ahmed@example.com",
        "password": "secret123", "role": "admin",
    })
    assert registered.status_code == 201

    login = client.post("/api/auth/login", json={
        "username": "ahmed", "password": "secret123"})
    assert login.status_code == 200
    assert login.json()["role"] == "admin"

    # المدير يقدر يشوف المستخدمين، العامل لا
    assert client.get("/api/auth/users", headers={"x-role": "admin"}).status_code == 200
    assert client.get("/api/auth/users", headers={"x-role": "worker"}).status_code == 403


def test_invalid_login_and_invalid_role(client):
    bad_login = client.post("/api/auth/login", json={
        "username": "nobody", "password": "wrongpass"})
    assert bad_login.status_code == 401

    bad_role = client.post("/api/auth/register", json={
        "username": "sara", "email": "sara@example.com",
        "password": "secret123", "role": "superuser",
    })
    assert bad_role.status_code == 422
