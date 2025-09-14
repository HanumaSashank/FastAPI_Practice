from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url="postgresql://postgres:Umbc%404589@localhost:5432/fastapi_practice"

engine=create_engine(db_url)

session = sessionmaker(autocommit=False, autoflush=False,bind=engine)