from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def list_expenses():
    return []