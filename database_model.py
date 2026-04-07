from sqlalchemy import Column, Integer, Float, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Product(Base):
    __tablename__ = "fastapi_products_v1"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200))
    description = Column(String(600))
    price = Column(Float)
    quantity = Column(Integer)
