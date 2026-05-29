from sqlalchemy.orm import Session
from . import models, schemas

def create_product(db: Session, product: schemas.ProductCreate):
    db_product = models.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_products(db: Session):
    return db.query(models.Product).all()

def get_product(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()

def add_to_cart(db: Session, cart_item: schemas.CartItemBase):
    product = get_product(db, cart_item.product_id)
    
    if cart_item.quantity <= 0:
        raise ValueError("Miktar 0 veya negatif olamaz!")
    
    if not product:
        raise ValueError("Ürün bulunamadı!")
    
    if product.stock < cart_item.quantity:
        raise ValueError("Yetersiz stok!")
    
    db_cart = models.CartItem(**cart_item.dict())
    db.add(db_cart)
    db.commit()
    db.refresh(db_cart)
    return db_cart

def calculate_cart_total(db: Session):
    items = db.query(models.CartItem).all()

    subtotal = 0
    total_items = 0

    for item in items:
        product = get_product(db, item.product_id)

        if product:
            subtotal += product.price * item.quantity
            total_items += item.quantity

    tax = subtotal * 0.18
    total = subtotal + tax

    return {
        "total_items": total_items,
        "subtotal": subtotal,
        "tax": tax,
        "total": total
    }