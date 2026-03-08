# basic app working --> command --> uvicorn main:app --reload
from fastapi import FastAPI, APIRouter, HTTPException
from config import collection
from database.schemas import all_tasks
from database.models import Todo
from bson.objectid import ObjectId
from datetime import datetime

app = FastAPI()
router = APIRouter()

@router.get("/")
async def get_all_todos():
    data = collection.find({"is_deleted":False})
    return all_tasks(data)

@router.post("/")
async def create_task(new_task: Todo):
    try:
        resp = collection.insert_one(dict(new_task))
        return {"status_code":200, "id":str(resp.inserted_id)}
    except Exception as e:
        return HTTPException(status_code=500, details=f"Some error occured {e}")

@router.put("/{task_id}")
async def update_task(task_id:str,updated_task:Todo):
    try:
        id = ObjectId(task_id)
        existing_doc = collection.find_one({"_id":id,"is_deleted":False})
        if not existing_doc:
            return HTTPException(status_code=404, detail=f"Task does not exists")
        updated_task.updated_at = datetime.timestamp(datetime.now())
        resp = collection.update_one({"_id":id}, {"$set":dict(updated_task)})
        return {"status_code":200, "message":"Task Updated Successfully"}
    except Exception as e:
        pass

@router.delete("/{task_id}")
async def delete_task(task_id:str):
    try:
        id = ObjectId(task_id)
        existing_doc = collection.find_one({"_id":id,"is_deleted":False})
        if not existing_doc:
            return HTTPException(status_code=404, detail=f"Task does not exists")
        resp = collection.update_one({"_id":id}, {"$set":{"is_deleted":True}}) #soft delete
        return {"status_code":200, "message":"Task Updated Successfully"}
    except Exception as e:
        return HTTPException(status_code=500, detail=f"Some error occured {e}")


app.include_router(router)







# @app.get("/")
# def root():
#     return {"Hello": "World"}

# items = []
# # curl -X POST -H "Conten-Type: application/json" "http://127.0.0.1:8000/items?item=onion 
# @app.post("/items")
# def create_item(item:str):
#     items.append(item)
#     return items

# @app.get("/items")
# def list_items(limit: int= 10):
#     return items[0:limit]



# # viewing an item
# # curl -X GET http://127.0.0.1:8000/items/0
# @app.get("/items/{item_id}")
# def get_items(item_id: int) -> str:
#     # item = items[item_id]  #check the error here with item_id>len(items)
#     # return item
#     if item_id < len(items):
#         return items[item_id]
#     else:
#         raise HTTPException(status_code=404, detail=f"Item {item_id} not found")