from fastapi import FastAPI
from fastapi import HTTPException


from app.database import get_connection
from app.schemas import Item,Date
from datetime import date
app = FastAPI()

@app.get("/")
async def root():
    return "你好呀！"

@app.post("/expense/search")
async def search_expense(query:Date ):
    return get_expense(
        start_date=query.starter,
        end_date=query.endian,
    )


@app.get("/expense")
def get_expense(start_date:date|None=None,end_date:date|None=None):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            sql="""SELECT * FROM expenses WHERE 1=1"""
            if start_date is not None :
                sql+="AND expense_date >= %s"
            if end_date is not None :
                sql+="AND expense_date <= %s"
            sql+="ORDER BY id "
            cursor.execute(sql,(start_date,end_date))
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
async def update_expense(id:int, item: Item):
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


