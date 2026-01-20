"""
Audit logging for tracking all actions in the system.

Provides comprehensive logging of:
- User actions
- Automation executions
- AI interactions
- Data access
"""

import json
import uuid
from datetime import datetime
from typing import Optional, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.audit import AuditLog


async def log_action(
    db: AsyncSession,
    user_id: str,
    action: str,
    category: str,
    *,
    actor_type: str = "user",
    actor_id: Optional[str] = None,
    details: Optional[Dict[str, Any]] = None,
    entity_type: Optional[str] = None,
    entity_id: Optional[str] = None,
    status: str = "success",
    error_message: Optional[str] = None,
    ai_involved: bool = False,
    ai_model: Optional[str] = None,
    ai_prompt_hash: Optional[str] = None,
    data_was_masked: bool = False,
    masked_fields: Optional[list] = None,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None,
) -> AuditLog:
    """
    Log an action to the audit trail.
    
    Args:
        db: Database session
        user_id: ID of the user this action relates to
        action: Action identifier (e.g., "email.send", "bill.pay")
        category: Category (email, calendar, finance, staff, etc.)
        actor_type: Who performed the action (user, automation, ai)
        actor_id: ID of the actor (rule_id for automation)
        details: Additional details (will be JSON encoded)
        entity_type: Type of entity affected
        entity_id: ID of entity affected
        status: Result status (success, failure, pending)
        error_message: Error message if status is failure
        ai_involved: Whether AI was involved in this action
        ai_model: AI model used (if applicable)
        ai_prompt_hash: Hash of AI prompt (never store actual prompt)
        data_was_masked: Whether data was masked before processing
        masked_fields: List of fields that were masked
        ip_address: Client IP address
        user_agent: Client user agent
        
    Returns:
        Created AuditLog record
        
    Example:
        await log_action(
            db,
            user_id=user.id,
            action="email.send",
            category="email",
            actor_type="automation",
            actor_id=rule.id,
            details={"recipient": "[EMAIL_1]", "subject": "Re: Meeting"},
            entity_type="email",
            entity_id=email_id,
            ai_involved=True,
            ai_model="gpt-4",
            data_was_masked=True,
            masked_fields=["recipient"],
        )
    """
    audit_log = AuditLog(
        id=str(uuid.uuid4()),
        user_id=user_id,
        action=action,
        category=category,
        actor_type=actor_type,
        actor_id=actor_id,
        details=json.dumps(details) if details else None,
        entity_type=entity_type,
        entity_id=entity_id,
        status=status,
        error_message=error_message,
        ai_involved=ai_involved,
        ai_model=ai_model,
        ai_prompt_hash=ai_prompt_hash,
        data_was_masked=data_was_masked,
        masked_fields=json.dumps(masked_fields) if masked_fields else None,
        ip_address=ip_address,
        user_agent=user_agent,
        created_at=datetime.utcnow(),
    )
    
    db.add(audit_log)
    await db.flush()  # Get the ID without committing
    
    return audit_log


class AuditContext:
    """
    Context manager for automatic audit logging.
    
    Usage:
        async with AuditContext(db, user_id, "email.send", "email") as audit:
            # Do action
            audit.set_entity("email", email_id)
            audit.add_detail("recipient", masked_email)
            # If error occurs, it's automatically logged
    """
    
    def __init__(
        self,
        db: AsyncSession,
        user_id: str,
        action: str,
        category: str,
        actor_type: str = "user",
        actor_id: Optional[str] = None,
    ):
        self.db = db
        self.user_id = user_id
        self.action = action
        self.category = category
        self.actor_type = actor_type
        self.actor_id = actor_id
        self.details: Dict[str, Any] = {}
        self.entity_type: Optional[str] = None
        self.entity_id: Optional[str] = None
        self.ai_involved = False
        self.ai_model: Optional[str] = None
        self.data_was_masked = False
        self.masked_fields: list = []
        self.status = "success"
        self.error_message: Optional[str] = None
    
    def set_entity(self, entity_type: str, entity_id: str):
        """Set the entity being acted upon."""
        self.entity_type = entity_type
        self.entity_id = entity_id
    
    def add_detail(self, key: str, value: Any):
        """Add a detail to the audit log."""
        self.details[key] = value
    
    def set_ai(self, model: str, prompt_hash: Optional[str] = None):
        """Record AI involvement."""
        self.ai_involved = True
        self.ai_model = model
    
    def set_masked(self, fields: list):
        """Record that data was masked."""
        self.data_was_masked = True
        self.masked_fields = fields
    
    def set_error(self, message: str):
        """Record an error."""
        self.status = "failure"
        self.error_message = message
    
    async def __aenter__(self):
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.status = "failure"
            self.error_message = str(exc_val)
        
        await log_action(
            self.db,
            self.user_id,
            self.action,
            self.category,
            actor_type=self.actor_type,
            actor_id=self.actor_id,
            details=self.details if self.details else None,
            entity_type=self.entity_type,
            entity_id=self.entity_id,
            status=self.status,
            error_message=self.error_message,
            ai_involved=self.ai_involved,
            ai_model=self.ai_model,
            data_was_masked=self.data_was_masked,
            masked_fields=self.masked_fields if self.masked_fields else None,
        )
        
        # Don't suppress exceptions
        return False
