from fastapi import FastAPI
from typing import List
from models import Item
from database import get_connection

app = FastAPI()

@app.get("/api/data", response_model=List[Item])
async def get_data():
    conn = await get_connection()
    rows = await conn.fetch("SELECT id, name, value FROM items")
    await conn.close()
    return [Item(id=row['id'], name=row['name'], value=row['value']) for row in rows]

@app.post("/api/data")
async def save_data(items: List[Item]):
    conn = await get_connection()
    for item in items:
        if item.id:
            await conn.execute(
                "UPDATE items SET name=$1, value=$2 WHERE id=$3",
                item.name, item.value, item.id
            )
        else:
            await conn.execute(
                "INSERT INTO items(name, value) VALUES($1, $2)",
                item.name, item.value
            )
    await conn.close()
    return {"status": "ok"}
