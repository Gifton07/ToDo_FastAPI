
import asyncio
from pymongo import AsyncMongoClient


async def test_connection():

    client = AsyncMongoClient(
        "mongodb://localhost:27017",
        serverSelectionTimeoutMS=5000
    )

    try:
        await client.admin.command("ping")
        print("MongoDB connected successfully!")

        db = client["ToDo_Database"]

        print("Database:", db.name)

    except Exception as e:
        print("MongoDB connection failed:", e)

    finally:
        await client.close()


asyncio.run(test_connection())
