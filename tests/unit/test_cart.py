import pytest
from app import schemas
from app.crud import create_product, add_to_cart, calculate_cart_total


def test_create_product(db_session):
    product_data = schemas.ProductCreate(name="Laptop", price=15000, stock=10)
    product = create_product(db_session, product_data)
    
    assert product.id is not None
    assert product.name == "Laptop"
    assert product.price == 15000
    assert product.stock == 10


def test_add_to_cart(db_session):
    
    product_data = schemas.ProductCreate(name="Telefon", price=8000, stock=5)
    product = create_product(db_session, product_data)
    
    
    cart_item = schemas.CartItemBase(product_id=product.id, quantity=2)
    cart = add_to_cart(db_session, cart_item)
    
    assert cart.product_id == product.id
    assert cart.quantity == 2


def test_calculate_cart_total(db_session):
    
    p1 = create_product(db_session, schemas.ProductCreate(name="Kitap", price=100, stock=10))
    p2 = create_product(db_session, schemas.ProductCreate(name="Defter", price=50, stock=10))
    
  
    add_to_cart(db_session, schemas.CartItemBase(product_id=p1.id, quantity=3))
    add_to_cart(db_session, schemas.CartItemBase(product_id=p2.id, quantity=1))
    
    total = calculate_cart_total(db_session)
    
    assert total["total_items"] == 4
    assert total["subtotal"] == 350
    assert total["tax"] == 63
    assert total["total"] == 413


@pytest.mark.parametrize("quantity, expected_error", [
    (0, "Yetersiz stok!"),
    (100, "Yetersiz stok!")
])
def test_add_to_cart_invalid_quantity(db_session, quantity, expected_error):
    product = create_product(db_session, schemas.ProductCreate(name="Kalem", price=10, stock=5))
    cart_item = schemas.CartItemBase(product_id=product.id, quantity=quantity)
    
    with pytest.raises(ValueError):
        add_to_cart(db_session, cart_item)