from fastapi import FastAPI, Depends, HTTPException
from app.knowledge import suggest_article
from sqlalchemy.orm import Session
from app.classifier import sort_ticket
from app.db import Base, engine, get_db
from app.models import Ticket, TicketCreate, TicketOut, TicketUpdate
from dotenv import load_dotenv

load_dotenv()
Base.metadata.create_all(engine)

app = FastAPI(title="Sweep")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tickets", response_model=TicketOut)
def create_ticket(data: TicketCreate, db: Session = Depends(get_db)):
    category, priority, method = sort_ticket(data.title, data.description)
    print("ticket sorted by", method)
    ticket = Ticket(
        title=data.title,
        description=data.description,
        requester=data.requester,
        category=category,
        priority=priority,
        classified_by=method,
    )
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket


@app.get("/tickets", response_model=list[TicketOut])
def list_tickets(status: str | None = None, db: Session = Depends(get_db)):
    query = db.query(Ticket)
    if status is not None:
        query = query.filter(Ticket.status == status)
    return query.order_by(Ticket.id.desc()).all()

@app.get("/tickets/{ticket_id}", response_model=TicketOut)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.get(Ticket, ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


@app.patch("/tickets/{ticket_id}", response_model=TicketOut)
def update_ticket(ticket_id: int, data: TicketUpdate, db: Session = Depends(get_db)):
    ticket = db.get(Ticket, ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    if data.category is not None:
        ticket.category = data.category
    if data.priority is not None:
        ticket.priority = data.priority
    if data.status is not None:
        ticket.status = data.status

    db.commit()
    db.refresh(ticket)
    return ticket

@app.get("/stats")
def stats(db: Session = Depends(get_db)):
    tickets = db.query(Ticket).all()

    by_category = {}
    by_priority = {}
    open_count = 0
    for ticket in tickets:
        by_category[ticket.category] = by_category.get(ticket.category, 0) + 1
        by_priority[ticket.priority] = by_priority.get(ticket.priority, 0) + 1
        if ticket.status == "open":
            open_count += 1

    return {
        "total": len(tickets),
        "open": open_count,
        "by_category": by_category,
        "by_priority": by_priority,
    }

@app.get("/tickets/{ticket_id}/suggestion")
def get_suggestion(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.get(Ticket, ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    article = suggest_article(ticket.category)
    if article is None:
        return {"message": "No help article for this category yet"}
    return article