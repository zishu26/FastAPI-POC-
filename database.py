import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from urllib.parse import quote_plus

load_dotenv()

user = os.getenv("DB_USER")
password = quote_plus(os.getenv("DB_PASSWORD"))
host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
db = os.getenv("DB_NAME")

db_url = f"mysql+pymysql://{user}:{password}@{host}:{port}/{db}"

engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)