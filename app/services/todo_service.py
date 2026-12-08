from datetime import datetime , timezone

from bson import ObjectId
from pymongo import ReturnDocument

from fastapi import HTTPException ,status



def serialize_todo(todo : dict):

    return{
        "id" : str(todo["_id"]),
        "title" : todo["title"],
        "description" : todo.get("description"),
        "complete" : todo["complete"],
        "created_at" : todo["created_at"]
    }


async def create_todo(db , todo_data : dict) :

    todo_data["created_at"] = datetime.now(timezone.utc)

    result = await db.ToDos.insert_one(todo_data)

    new_todo = await db.ToDos.find_one(
               { "_id" : result.inserted_id }) # id from mongodb
    return serialize_todo(new_todo)



async def get_all_todos(db):

    cursor = db.ToDos.find().sort("created_at" , -1)

    todos = await cursor.to_list(length = 100)

    return [serialize_todo(todo) for todo in todos]



async def get_todo_by_ID(db , todo_id : str):

    if not ObjectId.is_valid(todo_id):

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail= " Invalid ToDo ID"
        )


    todo = await db.ToDos.find_one(
        {"_id" : ObjectId(todo_id)})


    if todo is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail= "ToDo Not Found"
        )

    return serialize_todo(todo)


async def update_todo(db , todo_id : str , updated_data : dict):

    if not ObjectId.is_valid(todo_id):
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail="Invalid ToDo ID"
        )

    if not updated_data:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail= "Empty Update Feild"
        )

    updated_todo =  await db.ToDos.find_one_and_update(
        {"_id" : ObjectId(todo_id)},
        {"$set" : updated_data},
        return_document = ReturnDocument.AFTER
    )


    if updated_todo is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail= "ToDo not found"
        )

    return serialize_todo(updated_todo)



async def delete_todo(db,todo_id : str):

    if not ObjectId.is_valid(todo_id):
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail="Invalid ToDo ID"
        )

    result = await db.ToDos.delete_one(
        {"_id" : ObjectId(todo_id)}
    )


    if result.deleted_count == 0:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail= "ToDo not found"
            )

    return{
        "message" : "ToDo is Deleted Successfully"
    }