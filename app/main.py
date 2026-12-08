from fastapi import FastAPI
from app.database import get_connection

app = FastAPI()

@app.get("/")
async def root():
    return []

@app.get("/expense")
def get_expense():
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
            SELECT * 
            FROM expenses
            ORDER BY id 
            """)
            return cursor.fetchall()