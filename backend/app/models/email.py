"""Email models."""

from datetime import datetime
from typing import Optional
from sqlalchemy import String, Boolean, DateTime, Text, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Email(Base):
    """Email record model."""
    
    __tablename__ = "emails"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Provider info
    provider: Mapped[str] = mapped_column(String(50))  # gmail, outlook
    provider_message_id: Mapped[str] = mapped_column(String(255), index=True)
    thread_id: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    # Email metadata
    subject: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    from_email: Mapped[str] = mapped_column(String(255))
    from_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    to_emails: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # JSON array
    cc_emails: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # JSON array
    
    # Content
    body_text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    body_html: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    snippet: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Classification
    folder: Mapped[str] = mapped_column(String(50), default="inbox")  # inbox, sent, archived, trash
    urgency: Mapped[str] = mapped_column(String(20), default="normal")  # critical, important, normal, low
    category: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)  # meeting, receipt, newsletter, etc.
    
    # Status
    is_read: Mapped[bool] = mapped_column(Boolean, default=False)
    is_starred: Mapped[bool] = mapped_column(Boolean, default=False)
    has_attachments: Mapped[bool] = mapped_column(Boolean, default=False)
    has_receipt: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # AI processing
    ai_summary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    ai_action_items: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # JSON array
    auto_response_sent: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Timestamps
    received_at: Mapped[datetime] = mapped_column(DateTime, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    # Relationships
    attachments: Mapped[list["EmailAttachment"]] = relationship(
        "EmailAttachment", back_populates="email", cascade="all, delete-orphan"
    )


class EmailAttachment(Base):
    """Email attachment model."""
    
    __tablename__ = "email_attachments"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    email_id: Mapped[str] = mapped_column(String(36), ForeignKey("emails.id"), index=True)
    
    filename: Mapped[str] = mapped_column(String(255))
    content_type: Mapped[str] = mapped_column(String(100))
    size_bytes: Mapped[int] = mapped_column(Integer)
    
    # S3 storage
    s3_key: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # If this is a receipt/invoice
    is_receipt: Mapped[bool] = mapped_column(Boolean, default=False)
    extracted_data: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # JSON
    
    # Relationships
    email: Mapped["Email"] = relationship("Email", back_populates="attachments")
