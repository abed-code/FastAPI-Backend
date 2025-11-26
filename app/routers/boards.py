from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import joinedload
from sqlmodel import select
from app import models, schemas
from app.database import SessionDep

router = APIRouter(prefix="/boards", tags=["boards"])


@router.get("/", response_model=list[schemas.BoardResponse])
def get_boards(session: SessionDep):
    statement = select(models.Board)
    boards = session.exec(statement).all()
    return boards


@router.get("/{board_id}", response_model=schemas.BoardWithColumnsResponse)
def get_board(board_id: str, session: SessionDep):
    statement = (
        select(models.Board)
        .where(models.Board.id == board_id)
        .options(
            joinedload(models.Board.columns)
            .joinedload(models.BoardColumn.tickets)
            .joinedload(models.Ticket.assignee)
        )
    )
    db_board = session.exec(statement).first()

    print(db_board)

    if not db_board:
        raise HTTPException(status_code=404, detail="Board not found")
    return db_board


@router.post("/", response_model=schemas.BoardResponse)
def create_board(board: schemas.BoardCreate, user_id: str, session: SessionDep):
    db_board = models.Board(name=board.name, user_id=user_id)
    session.add(db_board)
    session.commit()
    session.refresh(db_board)
    return db_board


@router.put("/{board_id}", response_model=schemas.BoardResponse)
def update_board(board_id: str, board: schemas.BoardCreate, session: SessionDep):
    db_board = session.get(models.Board, board_id)
    if not db_board:
        raise HTTPException(status_code=404, detail="Board not found")
    db_board.name = board.name
    session.commit()
    session.refresh(db_board)
    return db_board


@router.delete("/{board_id}")
def delete_board(board_id: str, session: SessionDep):
    db_board = session.get(models.Board, board_id)
    if not db_board:
        raise HTTPException(status_code=404, detail="Board not found")
    session.delete(db_board)
    session.commit()
    return {"message": "Board deleted successfully"}


@router.post("/{board_id}/columns/", response_model=schemas.BoardColumnResponse)
def create_column(
    board_id: str, column: schemas.BoardColumnCreate, session: SessionDep
):
    db_board = session.get(models.Board, board_id)
    if not db_board:
        raise HTTPException(status_code=404, detail="Board not found")
    db_column = models.BoardColumn(name=column.name, board_id=board_id)
    session.add(db_column)
    session.commit()
    session.refresh(db_column)
    return db_column


@router.put(
    "/{board_id}/columns/{column_id}", response_model=schemas.BoardColumnResponse
)
def update_column(
    _board_id: str,
    column_id: str,
    column: schemas.BoardColumnCreate,
    session: SessionDep,
):
    db_column = session.get(models.BoardColumn, column_id)
    if not db_column:
        raise HTTPException(status_code=404, detail="Column not found")
    db_column.name = column.name
    session.commit()
    session.refresh(db_column)
    return db_column


@router.delete("/{board_id}/columns/{column_id}")
def delete_column(_board_id: str, column_id: str, session: SessionDep):
    db_column = session.get(models.BoardColumn, column_id)
    if not db_column:
        raise HTTPException(status_code=404, detail="Column not found")
    session.delete(db_column)
    session.commit()
    return {"message": "Column deleted successfully"}
