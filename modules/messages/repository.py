from datetime import datetime
from typing import Any

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo import DESCENDING

from .model import Message


class MessageRepository:
    def __init__(self, db: AsyncIOMotorDatabase) -> None:
        self.collection = db.get_collection("messages")

    @staticmethod
    def _to_model(doc: dict[str, Any]) -> Message:
        return Message(
            id=str(doc["_id"]),
            text=str(doc.get("text", "")),
            created_at=doc["created_at"],
        )

    async def create(self, *, text: str, created_at: datetime) -> Message:
        doc = {"text": text, "created_at": created_at}
        result = await self.collection.insert_one(doc)
        return Message(id=str(result.inserted_id), text=text, created_at=created_at)

    async def get_all(self, *, limit: int) -> list[Message]:
        docs = await self.collection.find().sort("created_at", DESCENDING).to_list(length=limit)
        return [self._to_model(doc) for doc in docs]

    async def get_by_id(self, *, object_id: ObjectId) -> Message | None:
        doc = await self.collection.find_one({"_id": object_id})
        if doc is None:
            return None
        return self._to_model(doc)

    async def get_by_text_and_created_at(
        self,
        *,
        text: str,
        created_at: datetime,
        limit: int = 100,
    ) -> list[Message]:
        docs = await self.collection.find({"text": text, "created_at": created_at}).to_list(
            length=limit
        )
        return [self._to_model(doc) for doc in docs]

    async def update_text(self, *, object_id: ObjectId, text: str) -> int:
        result = await self.collection.update_one({"_id": object_id}, {"$set": {"text": text}})
        return result.matched_count

    async def delete(self, *, object_id: ObjectId) -> int:
        result = await self.collection.delete_one({"_id": object_id})
        return result.deleted_count
