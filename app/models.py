import uuid
from datetime import datetime
from sqlmodel import Field, Relationship, SQLModel


class User(SQLModel, table=True):
    __tablename__ = "users"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    email: str = Field(unique=True, index=True)
    password: str = Field(nullable=False)
    name: str = Field(nullable=False)
    created_at: datetime = Field(default=datetime.now)
    updated_at: datetime = Field(default=datetime.now)
    boards: list["Board"] = Relationship(back_populates="user")
    tickets: list["Ticket"] = Relationship(back_populates="assignee")


class Board(SQLModel, table=True):
    __tablename__ = "boards"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str = Field(nullable=False)
    created_at: datetime = Field(default=datetime.now)
    updated_at: datetime = Field(default=datetime.now)
    user_id: uuid.UUID = Field(foreign_key="users.id")
    user: User = Relationship(back_populates="boards")
    columns: list["BoardColumn"] = Relationship(back_populates="board")


class BoardColumn(SQLModel, table=True):
    __tablename__ = "board_columns"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str = Field(nullable=False)
    created_at: datetime = Field(default=datetime.now)
    updated_at: datetime = Field(default=datetime.now)
    board_id: uuid.UUID = Field(foreign_key="boards.id")
    board: Board = Relationship(back_populates="columns")
    tickets: list["Ticket"] = Relationship(back_populates="board_column")


class Ticket(SQLModel, table=True):
    __tablename__ = "tickets"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str = Field(nullable=False)
    description: str = Field(nullable=False)
    created_at: datetime = Field(default=datetime.now)
    updated_at: datetime = Field(default=datetime.now)
    board_column_id: uuid.UUID = Field(foreign_key="board_columns.id")
    board_column: BoardColumn = Relationship(back_populates="tickets")
    assignee_id: uuid.UUID = Field(foreign_key="users.id")
    assignee: User = Relationship(back_populates="tickets")

    @property
    def assignee_name(self):
        return self.assignee.name
