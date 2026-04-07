from fastapi import FastAPI, Depends
from model import Product
from database import session, engine
import database_model
from sqlalchemy.orm import Session

app = FastAPI()

database_model.Base.metadata.create_all(bind=engine)


@app.get("/")
def greet():
    return "Hello Md Zishan Ansari"


products = []


#
# ******************Initial Load(Start)***************************
#
# products = [
#     Product(id=1, name="phone", description="budget phone", price=90, quantity=10),
#     Product(id=2, name="laptop", description="Dev laptop", price=90, quantity=10),
#     Product(id=3, name="Monitor", description="LG Monitor", price=90, quantity=10),
#     Product(id=4, name="Mouse", description="bGaming mouse", price=90, quantity=10),
# ]

# def init_db():
#     db = session()

#     for product in  products:
#         db.add(database_model.Product(**product.model_dump()))

#     db.commit()

# init_db()
#
# ******************Initial Load(End)***************************
#


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_model.Product).all()
    return db_products


@app.get("/product/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        return db_product
    return "No product found"


@app.post("/product")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_model.Product(**product.model_dump()))
    db.commit()
    return product


@app.put("/product")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        db.refresh(db_product)
        return "Product updated successfully"
    else:
        return "No Product found"


@app.delete("/product/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted successfully"
    else:
        return "Product no found"
