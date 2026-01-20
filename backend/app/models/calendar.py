"""Calendar models."""

from datetime import datetime
from typing import Optional
from sqlalchemy import String, Boolean, DateTime, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Calendar(Base):
    """Calendar model for tracking connected calendars."""
    
    __tablename__ = "calendars"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Provider info
    provider: Mapped[str] = mapped_column(String(50))  # google, microsoft, apple
    provider_calendar_id: Mapped[str] = mapped_column(String(255))
    
    # Calendar metadata
    name: Mapped[str] = mapped_column(String(255))
    color: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    
    # Type
    calendar_type: Mapped[str] = mapped_column(String(50), default="personal")  # personal, work, family
    is_primary: Mapped[bool] = mapped_column(Boolean, default=False)
    is_family_calendar: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Sync settings
    sync_enabled: Mapped[bool] = mapped_column(Boolean, default=True)
    block_for_family: Mapped[bool] = mapped_column(Boolean, default=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    last_synced_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    
    # Relationships
    events: Mapped[list["CalendarEvent"]] = relationship(
        "CalendarEvent", back_populates="calendar", cascade="all, delete-orphan"
    )


class CalendarEvent(Base):
    """Calendar event model."""
    
    __tablename__ = "calendar_events"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    calendar_id: Mapped[str] = mapped_column(String(36), ForeignKey("calendars.id"), index=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Provider info
    provider_event_id: Mapped[str] = mapped_column(String(255))
    
    # Event details
    title: Mapped[str] = mapped_column(String(500))
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    location: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Timing
    start_time: Mapped[datetime] = mapped_column(DateTime, index=True)
    end_time: Mapped[datetime] = mapped_column(DateTime)
    is_all_day: Mapped[bool] = mapped_column(Boolean, default=False)
    timezone: Mapped[str] = mapped_column(String(50), default="UTC")
    
    # Recurrence
    is_recurring: Mapped[bool] = mapped_column(Boolean, default=False)
    recurrence_rule: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Attendees (JSON array)
    attendees: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Status
    status: Mapped[str] = mapped_column(String(50), default="confirmed")  # confirmed, tentative, cancelled
    response_status: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)  # accepted, declined, tentative
    
    # Classification
    event_type: Mapped[str] = mapped_column(String(50), default="meeting")  # meeting, family, personal, travel
    is_family_event: Mapped[bool] = mapped_column(Boolean, default=False)
    blocks_scheduling: Mapped[bool] = mapped_column(Boolean, default=True)
    
    # AI features
    ai_prep_notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    related_email_ids: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # JSON array
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
    
    # Relationships
    calendar: Mapped["Calendar"] = relationship("Calendar", back_populates="events")
