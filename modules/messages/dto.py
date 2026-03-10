from datetime import datetime

from pydantic import BaseModel

from .model import Message


class MessageIn(BaseModel):
    text: str


class MessageOut(BaseModel):
    id: str
    text: str
    created_at: datetime

    @classmethod
    def from_model(cls, message: Message) -> "MessageOut":
        return cls(id=message.id, text=message.text, created_at=message.created_at)


class DeleteMessageOut(BaseModel):
    deleted: bool
    id: str
