import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient


load_dotenv()


MSSQL_CONNECTION_STRING = os.getenv("MSSQL_CONNECTION_STRING")
MONGO_CONNECTION_STRING = os.getenv("MONGO_CONNECTION_STRING")
mongo_client = AsyncIOMotorClient(MONGO_CONNECTION_STRING)
mongo_db = mongo_client["stajyer_crud"]


engine = create_engine(MSSQL_CONNECTION_STRING)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_mongo_db():
    return mongo_db