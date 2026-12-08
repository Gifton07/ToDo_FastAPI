from fastapi import APIRouter, Depends , status

from app.database.mongodb import get_database
from app.schemas.pydantic_todo import (
    TodoCreate,
    TodoResponse,
    TodoUpdate
)

from app.services import todo_service

router = APIRouter(
    prefix="/todo",
    tags=["ToDo"]
)



@router.get("/",response_model= list[TodoResponse])
async def get_todos(db = Depends(get_database)):

    return await todo_service.get_all_todos(db)


@router.get("/{todo_id}" , response_model=TodoResponse)
async def get_todos(todo_id :str , db = Depends(get_database)):

    return await todo_service.get_todo_by_ID(db , todo_id )



@router.post("/" , response_model=TodoResponse , status_code= status.HTTP_201_CREATED)
async def create_todo(todo : TodoCreate , db = Depends(get_database)):

    return await todo_service.create_todo(db , todo.model_dump())


@router.patch("/{todo_id}" , response_model=TodoResponse)
async def patch_todo( todo_id : str , todo : TodoUpdate , db=Depends(get_database)):

    update_data = todo.model_dump(exclude_unset=True)

    return await todo_service.update_todo(db , todo_id , update_data)



@router.delete("/{todo_id}")

async def remove_todo( todo_id : str , db = Depends(get_database)):

    return await todo_service.delete_todo(db,todo_id)






# @router.get("/db_check")
# async def check_database(db=Depends(get_database)):

#     await db.command("ping")

#     return{
#         "message" : "MongoDb Dependency injection successfully",
#         "database" : db.name
#     }