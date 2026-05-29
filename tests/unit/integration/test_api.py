import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_product():
    response = client.post("/products/", json={
        "name": "Kulaklık",
        "price": 1200,
        "stock": 20
    })
    assert response.status_code == 200
    assert response.json()["name"] == "Kulaklık"

def test_add_to_cart():
    # Önce ürün oluştur
    product = client.post("/products/", json={
        "name": "Mouse", "price": 500, "stock": 10
    }).json()
    
    response = client.post("/cart/", json={
        "product_id": product["id"],
        "quantity": 2
    })
    assert response.status_code == 200