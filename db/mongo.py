import os
from typing import Optional

from fastapi import Request
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase


def mongo_uri() -> str:
    return os.getenv("MONGODB_URI", "mongodb://127.0.0.1:27017")


def mongo_db_name() -> str:
    return os.getenv("MONGODB_DB", "fastapi")


class Mongo:
    def __init__(self) -> None:
        self.client: Optional[AsyncIOMotorClient] = None
        self.db: Optional[AsyncIOMotorDatabase] = None

    def connect(self) -> None:
        if self.client is not None:
            return
        client = AsyncIOMotorClient(mongo_uri())
        self.client = client
        self.db = client[mongo_db_name()]

    def close(self) -> None:
        if self.client is None:
            return
        self.client.close()
        self.client = None
        self.db = None


mongo = Mongo()


def get_db(request: Request) -> AsyncIOMotorDatabase:
    db = request.app.state.mongo.db
    if db is None:
        raise RuntimeError("MongoDB is not connected")
    return db
