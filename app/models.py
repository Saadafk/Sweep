from datetime import datetime

from sqlalchemy import Column, Integer, String, Text, DateTime

from pydantic import BaseModel, Field
from app.db import Base
from typing import Literal

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    requester = Column(String(100), nullable=False)
    category = Column(String(20), default="other")
    priority = Column(String(10), default="medium")
    status = Column(String(20), default="open")
    classified_by = Column(String(20), default="keywords")
    created_at = Column(DateTime, default=datetime.now)

class TicketCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=1)
    requester: str = Field(min_length=1, max_length=100)

class TicketOut(BaseModel):
    id: int
    title: str
    description: str
    requester: str
    category: str
    priority: str
    status: str
    classified_by: str
    created_at: datetime

    model_config = {"from_attributes": True}

class TicketUpdate(BaseModel):
    category: Literal["security", "password", "hardware", "network", "access", "software", "other"] | None = None
    priority: Literal["low", "medium", "high"] | None = None
    status: Literal["open", "in_progress", "closed"] | None = None