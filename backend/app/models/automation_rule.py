"""Automation rule models."""

from datetime import datetime
from typing import Optional
from sqlalchemy import String, Boolean, DateTime, Text, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class AutomationRule(Base):
    """Automation rule model."""
    
    __tablename__ = "automation_rules"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Rule info
    name: Mapped[str] = mapped_column(String(255))
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    category: Mapped[str] = mapped_column(String(50))  # email, calendar, finance, staff, maintenance
    
    # Rule definition (JSON)
    # Format: {"conditions": [...], "actions": [...]}
    # Example condition: {"field": "email.from", "operator": "contains", "value": "board@company.com"}
    # Example action: {"type": "set_priority", "value": "urgent"}
    rule_definition: Mapped[str] = mapped_column(Text)
    
    # Approval settings
    requires_approval: Mapped[bool] = mapped_column(Boolean, default=False)
    auto_execute: Mapped[bool] = mapped_column(Boolean, default=True)
    
    # Status
    is_enabled: Mapped[bool] = mapped_column(Boolean, default=True)
    is_system_rule: Mapped[bool] = mapped_column(Boolean, default=False)  # Built-in rules
    
    # Usage stats
    times_triggered: Mapped[int] = mapped_column(Integer, default=0)
    times_executed: Mapped[int] = mapped_column(Integer, default=0)
    last_triggered_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    
    # Learning
    # If user consistently approves/rejects this rule's actions, AI can suggest changes
    approval_rate: Mapped[Optional[float]] = mapped_column(nullable=True)  # 0-1
    suggested_auto_approve: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
