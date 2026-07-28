from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import SessionLocal, engine
from .models import Product, Base
from .schemas import ProductCreate, ProductResponse

Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {
        "message": "Terraform AWS Migration Demo"
    }


@app.post("/products", response_model=ProductResponse)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
):
    item = Product(
        name=product.name,
        price=product.price
    )

    db.add(item)
    db.commit()
    db.refresh(item)

    return item


@app.get("/products", response_model=list[ProductResponse])
def list_products(
    db: Session = Depends(get_db),
):
    return db.query(Product).all()