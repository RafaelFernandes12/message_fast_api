from datetime import datetime, timezone

from bson import ObjectId
from bson.errors import InvalidId
from fastapi import HTTPException

from .dto import DeleteMessageOut, MessageIn, MessageOut
from .model import Message
from .repository import MessageRepository


class MessageService:
    def __init__(self, repository: MessageRepository) -> None:
        self.repository = repository

    @staticmethod
    def _parse_message_id(message_id: str) -> ObjectId:
        try:
            return ObjectId(message_id)
        except (InvalidId, TypeError) as exc:
            raise HTTPException(status_code=400, detail="Invalid message id") from exc

    @staticmethod
    def _to_dto(message: Message) -> MessageOut:
        return MessageOut.from_model(message)

    async def create_message(self, payload: MessageIn) -> MessageOut:
        created_at = datetime.now(timezone.utc)
        message = await self.repository.create(text=payload.text, created_at=created_at)
        return self._to_dto(message)

    async def get_all_messages(self, limit: int) -> list[MessageOut]:
        messages = await self.repository.get_all(limit=limit)
        return [self._to_dto(message) for message in messages]

    async def get_message_by_id(self, message_id: str) -> MessageOut:
        object_id = self._parse_message_id(message_id)
        message = await self.repository.get_by_id(object_id=object_id)
        if message is None:
            raise HTTPException(status_code=404, detail="Message not found")
        return self._to_dto(message)

    async def get_messages_by_text_and_created_at(
        self,
        text: str,
        created_at: datetime,
    ) -> list[MessageOut]:
        messages = await self.repository.get_by_text_and_created_at(
            text=text,
            created_at=created_at,
        )
        return [self._to_dto(message) for message in messages]

    async def update_message(self, message_id: str, payload: MessageIn) -> MessageOut:
        object_id = self._parse_message_id(message_id)
        matched_count = await self.repository.update_text(object_id=object_id, text=payload.text)
        if matched_count == 0:
            raise HTTPException(status_code=404, detail="Message not found")

        updated_message = await self.repository.get_by_id(object_id=object_id)
        if updated_message is None:
            raise HTTPException(status_code=404, detail="Message not found")
        return self._to_dto(updated_message)

    async def delete_message(self, message_id: str) -> DeleteMessageOut:
        object_id = self._parse_message_id(message_id)
        deleted_count = await self.repository.delete(object_id=object_id)
        if deleted_count == 0:
            raise HTTPException(status_code=404, detail="Message not found")
        return DeleteMessageOut(deleted=True, id=message_id)
