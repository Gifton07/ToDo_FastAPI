from contextlib import asynccontextmanager

from fastapi import FastAPI
from pymongo import AsyncMongoClient


from app.config.settings import settings
from app.routers.todo_api import router as todo_router 


@asynccontextmanager
async def lifespan(app : FastAPI):

    client = AsyncMongoClient(
        settings.mongodb_url,
        serverSelectionTimeoutMS=5000
    )

    try:
        await client.admin.command("ping")

        print("MongoDB connected successfully")

        app.state.mongo_client = client
        app.state.database = client[settings.database_name]

        yield

    finally:

        await client.close()

        print("MongoDB connection closed")


app = FastAPI(lifespan=lifespan)
app.include_router(todo_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to Todo Management API"
    }
