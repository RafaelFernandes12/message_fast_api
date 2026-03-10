from contextlib import asynccontextmanager

from fastapi import FastAPI, Request

from db.mongo import get_db, mongo
from modules.messages.controller import router as messages_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    mongo.connect()
    app.state.mongo = mongo
    yield
    mongo.close()


app = FastAPI(lifespan=lifespan)
app.include_router(messages_router)


@app.get("/health")
async def health(request: Request):
    db = get_db(request)
    await db.command("ping")
    return {"ok": True}

@app.get("/")
def root():
    return {"message": "Hello, World!"}
