from fastapi import WebSocket


class Manager:
    def __init__(self):
        self.connections = []
    async def add(self,websocket:WebSocket):
        await websocket.accept()
        self.connections.append(websocket)
        print("Соединение установлено")
    def disconnect(self,websocket:WebSocket):
        self.connections.remove(websocket)
    async def broadcast(self,message:str):
        for connection in self.connections:
            await connection.send_text(message)
manager = Manager()