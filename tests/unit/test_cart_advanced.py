import pytest
from app import schemas
from app.crud import create_product, add_to_cart, calculate_cart_total

# ====================== ADVANCED UNIT TESTS ======================

def test_product_stock_reduction_simulation(db_session):
    """Stok kontrolü testi"""
    product = create_product(db_session, schemas.ProductCreate(name="Tablet", price=9000, stock=5))
    
    # Sepete 3 adet ekle
    add_to_cart(db_session, schemas.CartItemBase(product_id=product.id, quantity=3))
    
    # Stok hala aynı (şu an simüle ediyoruz)
    assert product.stock == 5

def test_calculate_cart_total_empty_cart(db_session):
    """Boş sepet testi"""
    total = calculate_cart_total(db_session)
    assert total["total_items"] == 0
    assert total["subtotal"] == 0
    assert total["total"] == 0

@pytest.mark.parametrize("price, quantity, expected_subtotal", [
    (100, 1, 100),
    (250, 4, 1000),
    (500, 2, 1000),
    (0, 5, 0),
])
def test_cart_total_calculation_various_cases(db_session, price, quantity, expected_subtotal):
    product = create_product(db_session, schemas.ProductCreate(name="Test Ürün", price=price, stock=10))
    add_to_cart(db_session, schemas.CartItemBase(product_id=product.id, quantity=quantity))
    
    total = calculate_cart_total(db_session)
    assert total["subtotal"] == expected_subtotal

@pytest.mark.smoke
def test_smoke_test(db_session):
    """Smoke test - temel fonksiyonlar çalışıyor mu?"""
    product = create_product(db_session, schemas.ProductCreate(name="Smoke Test", price=100, stock=1))
    assert product.id is not None