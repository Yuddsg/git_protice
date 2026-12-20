from decimal import Decimal
from pydantic import BaseModel
from datetime import date

class Item(BaseModel):
    description: str
    amount: Decimal
    expense_date: date
    use_id:int

class Date(BaseModel):
    starter: date|None= None
    endian: date|None=None
    use_id: int = None

class User(BaseModel):
    username:str
    password:str