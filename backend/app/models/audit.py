"""Audit logging models."""

from datetime import datetime
from typing import Optional
from sqlalchemy import String, DateTime, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class AuditLog(Base):
    """Audit log for tracking all actions in the system."""
    
    __tablename__ = "audit_logs"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Action info
    action: Mapped[str] = mapped_column(String(100), index=True)  # email.send, bill.pay, staff.message, etc.
    category: Mapped[str] = mapped_column(String(50), index=True)  # email, calendar, finance, staff, etc.
    
    # Actor
    actor_type: Mapped[str] = mapped_column(String(50))  # user, automation, ai
    actor_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)  # rule_id if automation
    
    # Details (JSON) - contains action-specific data
    # IMPORTANT: This should NEVER contain raw sensitive data
    # Sensitive data should be masked before logging
    details: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Related entities
    entity_type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)  # email, bill, contact, etc.
    entity_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    
    # Result
    status: Mapped[str] = mapped_column(String(50))  # success, failure, pending
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # AI interaction (if AI was involved)
    ai_involved: Mapped[bool] = mapped_column(default=False)
    ai_model: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    ai_prompt_hash: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)  # SHA-256 hash, not actual prompt
    
    # Data masking tracking
    data_was_masked: Mapped[bool] = mapped_column(default=False)
    masked_fields: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # JSON list of masked field names
    
    # Request context
    ip_address: Mapped[Optional[str]] = mapped_column(String(45), nullable=True)
    user_agent: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Timestamp
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
