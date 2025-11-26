from typing import List, Dict
from fastapi import WebSocket


class ConnectionManager:
    def __init__(self):
        # Dictionary to store connections, potentially grouped by board/user for targeted broadcasts
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

    async def broadcast(self, message: str):
        # Send the message to ALL currently connected clients
        for connection in self.active_connections:
            await connection.send_text(message)

    async def broadcast_json(self, data: Dict):
        # Send JSON data for structured updates (better than raw text)
        for connection in self.active_connections:
            await connection.send_json(data)


ws_manager = ConnectionManager()
