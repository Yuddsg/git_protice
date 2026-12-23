import secrets
import os

from fastapi import FastAPI,Response,HTTPException,Depends,Cookie,Response

from app.dependencies import get_current_userid
from app.redis_client import redis_client
from app.security import hash_password,verify_password
from app.database import get_connection
from app.schemas import Item,Date,User
from datetime import date
app = FastAPI()


@app.get("/")
async def root():
    return "你好呀！"

# 以下是Redis操作
@app.get("/expense/user/cookie")
def get_current_user(use_id: int= Depends(get_current_userid)):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
            SELECT username FROM users WHERE id=%s """,(use_id,))
            username=cursor.fetchone()
            if username is None:
                raise HTTPException(
                    status_code=401,
                    detail="用户不存在"
                )
            connection.commit()
    return {"username":username["username"]}



# 以下是mysql数据库
@app.post("/expense/search")
async def search_expense(query:Date,use_id:int= Depends(get_current_userid)):
    return get_expense(
        start_date=query.starter,
        end_date=query.endian,
        use_id=use_id
    )

# 已改
@app.get("/expense")
def get_expense(start_date:date|None=None,end_date:date|None=None,use_id: int= Depends(get_current_userid)):
    param=[]
    with get_connection() as connection:
        with connection.cursor() as cursor:
            sql="""SELECT * FROM expenses 
            WHERE use_id=%s"""
            sql2="""SELECT COUNT(*) AS expense_count,
            COALESCE(SUM(amount), 0) AS total_amount
            FROM expenses 
            WHERE use_id=%s"""
            param.append(use_id)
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
async def create_expense(item: Item,use_id: int= Depends(get_current_userid)):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
            INSERT INTO expenses( description, amount, expense_date,use_id) 
                VALUES( %s, %s, %s,%s) 
            """,(item.description,item.amount,item.expense_date,use_id))
            connection.commit()
            return { "message": "账单已创建"}

@app.delete("/expense/{id}")
async def delete_expense(id: int,use_id: int= Depends(get_current_userid)):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
            DELETE FROM expenses WHERE id = %s AND use_id=%s""",(id,use_id))
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="账单不存在")
            connection.commit()
            return {"message":"删除完成"}

@app.put("/expense/{id}")
async def update_expense(id:int, item: Item,use_id: int= Depends(get_current_userid)):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
            SELECT * FROM expenses WHERE id = %s AND use_id=%s""",(id,use_id))
            if cursor.fetchone() is None:
                raise HTTPException(status_code=404, detail="不存在")
            cursor.execute(
                """
                UPDATE expenses 
                SET description = %s, amount = %s, expense_date = %s 
                    WHERE id = %s AND use_id = %s
                """,(item.description,item.amount,item.expense_date,id,use_id))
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
async def login_user(user:User,response: Response,session_id:str|None=Cookie(default=None)):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
            SELECT password_hash ,id FROM users WHERE username = %s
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

            client=redis_client
            new_session_id=secrets.token_urlsafe(32)
            expire=int(os.environ["SESSION_EXPIRE_SECONDS"])
            with client.pipeline(transaction=True)as pipe:
                pipe.set(
                f"session:{new_session_id}",
                result["id"],
                ex=expire
            )
                if session_id :
                    pipe.delete(f"session:{session_id}")
                pipe.execute()

            response.set_cookie(
                key="session_id",
                value=new_session_id,
                httponly=True,
                max_age=expire,
                samesite="lax",
                secure=False,
            )

            return {"message":"登录成功",
                    "username":user.username,
                    "use_id":result["id"]}


@app.post("/expense/user/logout")
def logout_user(response:Response,
                session_id:str|None=Cookie(default=None)):
    if session_id:
        redis_client.delete("session_id")

    response.delete_cookie(key="session_id",path="/")
    return {"message":"退出登录成功"}