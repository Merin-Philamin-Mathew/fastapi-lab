# basic app working --> command --> uvicorn main:app --reload
from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/")
def root():
    return {"Hello": "World"}

items = []
# curl -X POST -H "Conten-Type: application/json" "http://127.0.0.1:8000/items?item=onion 
@app.post("/items")
def create_item(item:str):
    items.append(item)
    return items

@app.get("/items")
def list_items(limit: int= 10):
    return items[0:limit]



# viewing an item
# curl -X GET http://127.0.0.1:8000/items/0
@app.get("/items/{item_id}")
def get_items(item_id: int) -> str:
    # item = items[item_id]  #check the error here with item_id>len(items)
    # return item
    if item_id < len(items):
        return items[item_id]
    else:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")