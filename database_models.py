from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float


Base=declarative_base()

class product(Base):#base tells sqlalchemy to treat this class as a table in the database

    __tablename__="products"

    id = Column(Integer, primary_key=True, index=True)
    name= Column(String)
    description= Column(String)
    price= Column(Float)
    quantity= Column(Integer)