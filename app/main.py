from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import app.models as models
import app.schemas as schemas
from app.database import create_db_and_tables, SessionDep
from app.connection_manager import ws_manager
from app.routers import auth, boards, tickets


@asynccontextmanager
async def lifespan(_: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/")
def read_root():
    return {"message": "Hello, World!"}


@app.post("/users/", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, session: SessionDep):
    db_user = models.User(email=user.email, password=user.password, name=user.name)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user


app.include_router(auth.router)
app.include_router(boards.router)
app.include_router(tickets.router)


active_connections: list[WebSocket] = []


@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    await ws_manager.connect(websocket)

    try:
        while True:
            data = await websocket.receive_text()

            message = f"Client #{client_id} says: {data}"
            print(f"Received: {message}")

            for connection in active_connections:
                await connection.send_text(message)

    except WebSocketDisconnect:
        ws_manager.disconnect(websocket)
