from fastapi import FastAPI, HTTPException
from uvicorn import run
from pydantic import BaseModel

app = FastAPI()

items = []


@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.post("/item/create")
async def create_item(item: dict):
   items.append(item)
   return item

@app.put("/item/update/{item_id}")
async def update_item(item_id: int, item: dict):
    if 0 <= item_id < len(items):
        items[item_id] = item
        return item
    return {"error": "Item not found"}

#http exception example
@app.get("/items/{item_id}")
async def get_item(item_id: int):
    if 0 <= item_id < len(items):
        return items[item_id]
    raise HTTPException(status_code=404, detail="Item not found")

@app.get("/items")
async def get_items():
    return items


class Item(BaseModel):
    id: int
    name: str
    description: str 
    price: float
    tax: float

# New endpoint using Pydantic model for input validation
@app.post("/item/new")
async def create_item(item: Item):
   items.append(item)
   return item

#response model example
@app.get("/get/{item_id}", response_model=Item)
async def get_item(item_id: int)-> Item:
    if 0 <= item_id < len(items):
        return items[item_id]
    raise HTTPException(status_code=404, detail="Item not found")

## final remarks 
# pydantic uses type hints to validate data automatically. 
# exception handling is done using HTTPException from FastAPI.
