from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from sqlalchemy import select
from database.models import Messanger
from database.service import AsyncSess
from websocket_man import manager
from fastapi.middleware.cors import CORSMiddleware
from api import main_router

origins = [
    "http://127.0.0.1:8000",
    "http://localhost:5173"
]

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"]
)
app.include_router(
    main_router
)
@app.websocket('/ws/{username}')
async def websocket_handle(
    websocket:WebSocket,
    username:str,
    session:AsyncSess
):
    await manager.add(websocket)
    try:
        while True:
            message = await websocket.receive_text()
            data = f'{username}-{message}'
            await manager.broadcast(data)
            message = Messanger(
                message=data
            )
            session.add(message)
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
