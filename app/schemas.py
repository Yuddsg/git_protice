from decimal import Decimal
from pydantic import BaseModel
from datetime import date

class Item(BaseModel):
    description: str
    amount: Decimal
    expense_date: date

