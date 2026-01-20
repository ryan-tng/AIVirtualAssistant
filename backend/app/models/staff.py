"""Domestic staff models."""

from datetime import datetime
from typing import Optional
from sqlalchemy import String, Boolean, DateTime, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Staff(Base):
    """Domestic staff member model."""
    
    __tablename__ = "staff_members"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Personal info
    name: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(100))  # housekeeper, nanny, driver, chef, gardener, etc.
    email: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    phone: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)  # Encrypted
    
    # Routing keywords (used by AI to route tasks)
    # e.g., ["driver", "car", "pickup", "airport", "travel"]
    routing_keywords: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # JSON array
    
    # Contact preferences
    preferred_contact_method: Mapped[str] = mapped_column(String(50), default="sms")  # sms, whatsapp, email
    available_hours_start: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)  # "09:00"
    available_hours_end: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)  # "18:00"
    available_days: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)  # "mon,tue,wed,thu,fri"
    
    # Employment
    start_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    hourly_rate: Mapped[Optional[float]] = mapped_column(nullable=True)
    
    # Status
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # Private notes
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
    
    # Relationships
    messages: Mapped[list["StaffMessage"]] = relationship(
        "StaffMessage", back_populates="staff", cascade="all, delete-orphan"
    )


class StaffMessage(Base):
    """Message sent to/from staff member."""
    
    __tablename__ = "staff_messages"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    staff_id: Mapped[str] = mapped_column(String(36), ForeignKey("staff_members.id"), index=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Message content
    message: Mapped[str] = mapped_column(Text)
    direction: Mapped[str] = mapped_column(String(10))  # outbound, inbound
    
    # Delivery
    channel: Mapped[str] = mapped_column(String(50))  # sms, whatsapp, email
    delivery_status: Mapped[str] = mapped_column(String(50), default="pending")  # pending, sent, delivered, failed
    
    # Twilio tracking
    twilio_message_sid: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # Context
    triggered_by: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)  # manual, automation, ai_chat
    related_task_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    delivered_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    
    # Relationships
    staff: Mapped["Staff"] = relationship("Staff", back_populates="messages")
