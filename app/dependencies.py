from fastapi import Cookie, HTTPException
from app.redis_client import redis_client



def get_current_userid(session_id:str|None=Cookie(default=None)):
    if session_id is None:
        raise HTTPException(status_code=401, detail="请先登录")

    client = redis_client
    use_id = client.get(f"session:{session_id}")
    if use_id is None:
        raise HTTPException(status_code=401,detail="登录已过期")

    return int(use_id)