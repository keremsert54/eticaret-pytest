from pydantic import BaseModel
from typing import Optional

class ProductBase(BaseModel):
    name: str
    price: float
    stock: int

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int

    class Config:
        from_attributes = True   # ← Değiştirildi

class CartItemBase(BaseModel):
    product_id: int
    quantity: int = 1

class CartItem(CartItemBase):
    id: int

    class Config:
        from_attributes = True   # ← Değiştirildi

class CartTotal(BaseModel):
    total_items: int
    subtotal: float
    tax: float
    total: float