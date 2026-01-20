"""Gift tracking models."""

from datetime import datetime, date
from typing import Optional
from sqlalchemy import String, Boolean, DateTime, Text, ForeignKey, Float, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Gift(Base):
    """Gift sent to a contact."""
    
    __tablename__ = "gifts"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    contact_id: Mapped[str] = mapped_column(String(36), ForeignKey("contacts.id"), index=True)
    
    # Gift details
    name: Mapped[str] = mapped_column(String(255))
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    category: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)  # wine, book, flowers, etc.
    
    # Purchase info
    vendor_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    cost: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    # Occasion
    occasion: Mapped[str] = mapped_column(String(100))  # birthday, thank_you, holiday, congratulations, etc.
    date_sent: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Personal touch
    note_included: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Reception
    was_well_received: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    thank_you_received: Mapped[bool] = mapped_column(Boolean, default=False)
    feedback: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    # Relationships
    contact: Mapped["Contact"] = relationship("Contact", back_populates="gifts")


class GiftPreference(Base):
    """AI-learned gift preferences for contacts."""
    
    __tablename__ = "gift_preferences"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    contact_id: Mapped[str] = mapped_column(String(36), ForeignKey("contacts.id"), index=True)
    
    # Preference
    category: Mapped[str] = mapped_column(String(100))  # wine, books, experiences, etc.
    preference_type: Mapped[str] = mapped_column(String(50))  # likes, dislikes, allergic
    specifics: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # "Prefers red wine from Napa"
    
    # Learning source
    source: Mapped[str] = mapped_column(String(50))  # manual, ai_inferred, feedback
    confidence: Mapped[float] = mapped_column(Float, default=0.5)  # 0-1
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
