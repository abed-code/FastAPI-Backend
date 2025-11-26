from fastapi import APIRouter, HTTPException

from app import models, schemas
from app.connection_manager import ws_manager
from app.database import SessionDep

router = APIRouter(prefix="/tickets", tags=["tickets"])


@router.get("/{ticket_id}", response_model=schemas.TicketResponse)
def get_ticket(ticket_id: str, session: SessionDep):
    db_ticket = session.get(models.Ticket, ticket_id)
    if not db_ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return db_ticket


@router.post("/", response_model=schemas.TicketResponse)
def create_ticket(ticket: schemas.TicketCreate, session: SessionDep):
    db_ticket = models.Ticket(
        title=ticket.title,
        description=ticket.description,
        board_column_id=ticket.board_column_id,
        assignee_id=ticket.assignee_id,
    )
    session.add(db_ticket)
    session.commit()
    session.refresh(db_ticket)
    return db_ticket


@router.put("/{ticket_id}", response_model=schemas.TicketResponse)
async def update_ticket(
    ticket_id: str, ticket: schemas.TicketCreate, session: SessionDep
):
    db_ticket = session.get(models.Ticket, ticket_id)
    if not db_ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    db_ticket.title = ticket.title
    db_ticket.description = ticket.description
    db_ticket.board_column_id = ticket.board_column_id
    session.commit()
    session.refresh(db_ticket)

    ws_manager.broadcast_json(
        {
            "type": "ticket_updated",
            "ticket": db_ticket.model_dump(),
        }
    )

    return db_ticket


@router.delete("/{ticket_id}")
def delete_ticket(ticket_id: str, session: SessionDep):
    db_ticket = session.get(models.Ticket, ticket_id)
    if not db_ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    session.delete(db_ticket)
    session.commit()
    return {"message": "Ticket deleted successfully"}
