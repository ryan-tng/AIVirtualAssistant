"""Contact/CRM models."""

from datetime import datetime, date
from typing import Optional
from sqlalchemy import String, Boolean, DateTime, Text, ForeignKey, Date, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Contact(Base):
    """Contact model for personal CRM."""
    
    __tablename__ = "contacts"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Basic info
    first_name: Mapped[str] = mapped_column(String(100))
    last_name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    nickname: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # Contact info
    email: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    phone: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    address: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # Encrypted
    
    # Professional
    company: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    title: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    # Classification
    category: Mapped[str] = mapped_column(String(50), default="personal")  # vip, business, personal, family
    is_vip: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Important dates
    birthday: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    anniversary: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Gift preferences
    clothing_size: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    favorite_wine: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    favorite_restaurant: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    gift_preferences_notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    allergies_dietary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Relationship tracking
    last_interaction_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    interaction_count: Mapped[int] = mapped_column(Integer, default=0)
    engagement_score: Mapped[int] = mapped_column(Integer, default=50)  # 0-100
    
    # Notes
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
    
    # Relationships
    relationships: Mapped[list["ContactRelationship"]] = relationship(
        "ContactRelationship",
        foreign_keys="ContactRelationship.contact_id",
        back_populates="contact",
        cascade="all, delete-orphan",
    )
    gifts: Mapped[list["Gift"]] = relationship(
        "Gift", back_populates="contact", cascade="all, delete-orphan"
    )


class ContactRelationship(Base):
    """Relationship between contacts (e.g., spouse, assistant)."""
    
    __tablename__ = "contact_relationships"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    contact_id: Mapped[str] = mapped_column(String(36), ForeignKey("contacts.id"), index=True)
    related_contact_id: Mapped[str] = mapped_column(String(36), ForeignKey("contacts.id"))
    
    relationship_type: Mapped[str] = mapped_column(String(50))  # spouse, child, parent, assistant, colleague
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    # Relationships
    contact: Mapped["Contact"] = relationship(
        "Contact", foreign_keys=[contact_id], back_populates="relationships"
    )
    related_contact: Mapped["Contact"] = relationship(
        "Contact", foreign_keys=[related_contact_id]
    )
