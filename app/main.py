from fastapi import FastAPI
from fastapi import HTTPException

from app.security import hash_password,verify_password
from app.database import get_connection
from app.schemas import Item,Date,User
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
    param=[]
    with get_connection() as connection:
        with connection.cursor() as cursor:
            sql="""SELECT * FROM expenses 
            WHERE 1=1"""
            sql2="""SELECT COUNT(*) AS expense_count,
            COALESCE(SUM(amount), 0) AS total_amount
            FROM expenses 
            WHERE 1=1"""
            if start_date is not None :
                sql+=" AND expense_date >= %s"
                sql2 += " AND expense_date >= %s"
                param.append(start_date)
            if end_date is not None :
                sql+=" AND expense_date <= %s"
                sql2 += " AND expense_date <= %s"
                param.append(end_date)
            sql+=" ORDER BY id "
            cursor.execute(sql,tuple(param))
            read=cursor.fetchall()
            cursor.execute(sql2, tuple(param))
            summy=cursor.fetchone()
            return {
                "expenses":read,
                "summary":summy
            }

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

@app.post("/expense/user")
async def create_user(user:User):
    hashed_password = hash_password(user.password)
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
            INSERT INTO users(username,password_hash) 
            VALUES(%s,%s)
            """,(user.username,hashed_password))
            connection.commit()
            return {"message":"用户创建成功"}


@app.post("/expense/user/login")
async def login_user(user:User):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
            SELECT password_hash FROM users WHERE username = %s
            """,(user.username,))
            result=cursor.fetchone()
            if result is None:
                raise HTTPException(
                    status_code=401,
                    detail="用户名或密码错误"
                )
            hashed_password = result["password_hash"]
            if not verify_password(user.password, hashed_password):
                raise HTTPException(
                    status_code=401,
                    detail="用户名或密码错误"
                )
            return {"message":"登录成功",
                    "username":user.username}
