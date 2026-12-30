from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker, declarative_base
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from .config import settings

SQLALCHEMY_DATABASE_URL = URL.create(
    "postgresql+psycopg2",
    username=settings.database_username,
    password=settings.database_password,
    host=settings.database_hostname,
    port=settings.database_port,
    database=settings.database_name,
)

#Create a Session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# while True:
#     try:
#         conn = psycopg2.connect(host='localhost', port=5435, database='fastapi', user='postgres', password='Nagapostgres@123', cursor_factory=RealDictCursor)
#         cursor = conn.cursor() # This is used to execute the SQL Statements
#         print("Database connection was Successfull")
#         break
#     except Exception as error:
#         print("Connecting the database failed")
#         print("Error ", error)
#         time.sleep(2)

engine = create_engine(SQLALCHEMY_DATABASE_URL) # establishing the connection
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # to talk to the Database
Base = declarative_base()