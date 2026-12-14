from decimal import Decimal
from pydantic import BaseModel
from datetime import date

class Item(BaseModel):
    description: str
    amount: Decimal
    expense_date: date

class Date(BaseModel):
    starter: date|None= None
    expense_date: date|None= None
    endian: date