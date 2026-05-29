from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from . import models, schemas, crud

app = FastAPI(title="E-Ticaret Sepet Test Projesi")


SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

models.Base.metadata.create_all(bind=engine)

@app.post("/products/", response_model=schemas.Product)
def create_product_endpoint(product: schemas.ProductCreate):
    db = SessionLocal()
    try:
        return crud.create_product(db, product)
    finally:
        db.close()

@app.get("/products/", response_model=list[schemas.Product])
def get_products_endpoint():
    db = SessionLocal()
    try:
        return crud.get_products(db)
    finally:
        db.close()

@app.post("/cart/", response_model=schemas.CartItem)
def add_to_cart_endpoint(cart_item: schemas.CartItemBase):
    db = SessionLocal()
    try:
        return crud.add_to_cart(db, cart_item)
    finally:
        db.close()

@app.get("/cart/total")
def get_cart_total():
    db = SessionLocal()
    try:
        return crud.calculate_cart_total(db)
    finally:
        db.close()