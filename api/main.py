from fastapi import FastAPI, Request, WebSocket, WebSocketDisconnect
from sqlalchemy import select
from database.models import Messanger
from database.service import AsyncSess
from websocket_man import manager
from fastapi.middleware.cors import CORSMiddleware
from api import main_router
from api.user import get_user_by_token
from api.auth import config

app = FastAPI()
app.include_router(
    main_router
)
origins = [
    "http://localhost:5173",
    "http://localhost:5173/messenger",
    "http://127.0.0.1:8000"
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"]
)
@app.websocket('/ws/{username}')
async def websocket_handle(
    username:str,
    session:AsyncSess,
    websocket:WebSocket
):
    token = websocket.cookies.get(config.JWT_ACCESS_COOKIE_NAME)
    user = await get_user_by_token(token,session) if token else None

    if user is None:
        await websocket.close(code=1008)
        return
    await manager.add(websocket)
    try:
        while True:
            message = await websocket.receive_text()
            data = f'{username}-{message}'
            await manager.broadcast(data)
            new_message = Messanger(
                message=data,
                user=1
            )
            session.add(new_message)
            await session.commit()
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        await manager.broadcast(f"Пользователь {username} покинул чат")

@app.get('/get_messages')
async def get_messages(session:AsyncSess):
    query = select(Messanger)
    resp = await session.execute(query)
    data = resp.scalars().all()
    messages = []
    for i in data:
        messages.append(i.message)
    return messages
