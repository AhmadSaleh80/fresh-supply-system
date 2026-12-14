import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from core.database import Base, get_db
from models import user, product, shipment  # noqa: F401

# قاعدة بيانات اختبار في الذاكرة، منفصلة عن قاعدة التشغيل
engine = create_engine(
    "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
)
TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture()
def client():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    return TestClient(app)


def make_product(client, sku="MILK-001", quantity=50, expiry="2030-01-01T00:00:00"):
    return client.post("/api/inventory/products", json={
        "sku": sku, "name": "حليب طازج", "category": "ألبان",
        "quantity": quantity, "max_temperature": 4.0, "expiry_date": expiry,
    })
