from datetime import datetime

from fastapi import APIRouter, Depends, Query, Request

from db.mongo import get_db
from .dto import DeleteMessageOut, MessageIn, MessageOut
from .repository import MessageRepository
from .service import MessageService

router = APIRouter(prefix="/messages", tags=["messages"])


def get_message_service(request: Request) -> MessageService:
    db = get_db(request)
    repository = MessageRepository(db)
    return MessageService(repository)


@router.post("/", response_model=MessageOut, status_code=201)
async def create_message(
    payload: MessageIn,
    service: MessageService = Depends(get_message_service),
):
    return await service.create_message(payload)


@router.get("/", response_model=list[MessageOut])
async def get_all_messages(
    limit: int = Query(default=100, ge=1, le=500),
    service: MessageService = Depends(get_message_service),
):
    return await service.get_all_messages(limit)


@router.get("/search/", response_model=list[MessageOut])
async def get_messages_by_text_and_created_at(
    text: str,
    created_at: datetime,
    service: MessageService = Depends(get_message_service),
):
    return await service.get_messages_by_text_and_created_at(text=text, created_at=created_at)


@router.get("/{message_id}", response_model=MessageOut)
async def get_message_by_id(
    message_id: str,
    service: MessageService = Depends(get_message_service),
):
    return await service.get_message_by_id(message_id)


@router.put("/{message_id}", response_model=MessageOut)
async def update_message(
    message_id: str,
    payload: MessageIn,
    service: MessageService = Depends(get_message_service),
):
    return await service.update_message(message_id=message_id, payload=payload)


@router.delete("/{message_id}", response_model=DeleteMessageOut)
async def delete_message(
    message_id: str,
    service: MessageService = Depends(get_message_service),
):
    return await service.delete_message(message_id)
