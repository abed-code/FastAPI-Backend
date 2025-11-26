import uuid
from datetime import datetime
from sqlmodel import SQLModel


class UserBase(SQLModel):
    email: str
    name: str


class UserCreate(UserBase):
    password: str


class UserResponse(UserBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime


class BoardCreate(SQLModel):
    name: str


class BoardColumnBase(SQLModel):
    name: str


class TicketCreate(SQLModel):
    title: str
    description: str
    board_column_id: str
    assignee_id: str


class TicketResponse(SQLModel):
    id: uuid.UUID
    title: str
    description: str
    created_at: datetime
    updated_at: datetime
    board_column_id: uuid.UUID
    assignee_id: uuid.UUID


class TicketWithAssigneeResponse(TicketResponse):
    assignee_name: str


class BoardColumnResponse(BoardColumnBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime
    board_id: uuid.UUID


class BoardColumnWithTicketsResponse(BoardColumnResponse):
    tickets: list[TicketWithAssigneeResponse]


class BoardBase(SQLModel):
    name: str


class BoardResponse(BoardBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime
    user_id: uuid.UUID


class BoardWithColumnsResponse(BoardResponse):
    columns: list[BoardColumnWithTicketsResponse]


class BoardColumnCreate(SQLModel):
    name: str
