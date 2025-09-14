from fastapi import FastAPI
from models import product
from database import session, engine 
import database_models

app=FastAPI()
database_models.Base.metadata.create_all(bind=engine)# whatever the classes inheriting from Base will be created as tables in the database

@app.get("/")
def greet():
    return "welcome sashank"
# greet()

@app.get("/products")
def getallrpoducts():
    db=session()
    products=db.query(database_models.product).all()
    return products

products=[
    product(id=1,name="laptop",description="Laptop",price=50000,quantity=5),
    product(id=2,name="mobile",description="mobile",price=20000,quantity=10)
]

def init_db():
    db=session()
    count=db.query(database_models.product).count()
    if count!=0:
        db.close()
        return
    for prod in products:
        db.add(database_models.product(**prod.model_dump()))
    db.commit()
    db.close()
init_db()

@app.get("/products/{id}")
def getproductbyid(id:int):
    db=session()
    prod=db.query(database_models.product).filter(database_models.product.id==id).first()
    db.close()
    return prod
    # return products[id-1]

@app.post("/products")
def addproduct(prod:product):
    db=session()
    db.add(database_models.product(**prod.model_dump()))
    db.commit()
    db.close()
    # products.append(prod)
    # return products

@app.put("/products/{id}")
def updateproduct(id:int,prod:product):
    db=session()
    dbprod=db.query(database_models.product).filter(database_models.product.id==id).first()
    if not dbprod:
        return {"message":"product not found"}
    dbprod.name=prod.name
    dbprod.description=prod.description
    dbprod.price=prod.price
    dbprod.quantity=prod.quantity
    db.commit()
    db.close()
    return dbprod

@app.delete("/products/{id}")
def deleteproduct(id:int):
    db=session()
    dbprod=db.query(database_models.product).filter(database_models.product.id==id).first()
    if not dbprod:
        return {"message":"product not found"}
    db.delete(dbprod)
    db.commit()
    db.close()
    return {"message":"product deleted successfully"}
    