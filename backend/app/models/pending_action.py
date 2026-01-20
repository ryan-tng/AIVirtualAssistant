"""Pending action (approval queue) models."""

from datetime import datetime
from typing import Optional
from sqlalchemy import String, Boolean, DateTime, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class PendingAction(Base):
    """Pending action awaiting user approval."""
    
    __tablename__ = "pending_actions"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Action type
    action_type: Mapped[str] = mapped_column(String(50))  # send_email, pay_bill, create_event, message_staff, etc.
    category: Mapped[str] = mapped_column(String(50))  # email, calendar, finance, staff, etc.
    
    # Priority
    priority: Mapped[str] = mapped_column(String(20), default="medium")  # high, medium, low
    
    # Action details (JSON)
    # Contains all info needed to execute the action
    action_data: Mapped[str] = mapped_column(Text)
    
    # Display info
    title: Mapped[str] = mapped_column(String(500))
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    ai_recommendation: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # AI's suggested action
    
    # Source
    triggered_by: Mapped[str] = mapped_column(String(50))  # automation_rule, ai_suggestion, manual
    rule_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("automation_rules.id"), nullable=True)
    
    # Related entities
    related_email_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    related_contact_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    related_bill_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    
    # Status
    status: Mapped[str] = mapped_column(String(50), default="pending")  # pending, approved, rejected, expired, executed
    
    # Resolution
    resolved_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    resolved_by: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)  # user, auto_expire
    resolution_notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Modification (if user modified before approving)
    was_modified: Mapped[bool] = mapped_column(Boolean, default=False)
    modified_action_data: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Expiry
    expires_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
