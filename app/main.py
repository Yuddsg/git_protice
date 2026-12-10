from fastapi import FastAPI
from fastapi import HTTPException


from app.database import get_connection
from app.schemas import Item

app = FastAPI()

@app.get("/")
async def root():
    return "你好呀！"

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

@app.post("/expense")
async def create_expense(item: Item):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
            INSERT INTO expenses( description, amount, expense_date) 
                VALUES( %s, %s, %s) 
            """,(item.description,item.amount,item.expense_date))
            connection.commit()
            return { "message": "账单已创建"}

@app.delete("/expense/{id}")
async def delete_expense(id: int):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
            DELETE FROM expenses WHERE id = %s """,(id,))
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="账单不存在")
            connection.commit()
            return {"message":"删除完成"}

@app.put("/expense/{id}")
async def update_enpense(id:int, item: Item):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
            SELECT * FROM expenses WHERE id = %s """,(id,))
            if cursor.fetchone is None:
                raise HTTPException(status_code=404, detail="不存在")
            cursor.execute(
                """
                UPDATE expenses 
                SET description = %s, amount = %s, expense_date = %s 
                    WHERE id = %s
                """,(item.description,item.amount,item.expense_date,id))
            connection.commit()
            return {"message":"更新完成"}
