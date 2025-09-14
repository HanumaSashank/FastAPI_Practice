from pydantic import BaseModel

class product(BaseModel): # baseModel tells FastAPI to treat this class as a data model
    id: int
    name: str
    description: str
    price: float
    quantity: int

    # def __init__(self, id: int, name: str, description: str, price: float, quantity: int):
    #     self.id = id
    #     self.name = name
    #     self.description = description
    #     self.price = price
    #     self.quantity = quantity