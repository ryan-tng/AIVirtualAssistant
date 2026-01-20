"""Vendor models."""

from datetime import datetime, date
from typing import Optional
from sqlalchemy import String, Boolean, DateTime, Text, ForeignKey, Float, Date, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Vendor(Base):
    """Approved vendor model."""
    
    __tablename__ = "vendors"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Basic info
    name: Mapped[str] = mapped_column(String(255))
    category: Mapped[str] = mapped_column(String(100))  # chef, catering, cleaning, landscaping, etc.
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Contact
    contact_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    email: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    phone: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    website: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    address: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Verification
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    verification_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    has_insurance: Mapped[bool] = mapped_column(Boolean, default=False)
    insurance_expiry: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    has_license: Mapped[bool] = mapped_column(Boolean, default=False)
    license_number: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # NDA
    has_nda: Mapped[bool] = mapped_column(Boolean, default=False)
    nda_signed_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    nda_expiry_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Rating
    personal_rating: Mapped[Optional[float]] = mapped_column(Float, nullable=True)  # 1-5
    times_used: Mapped[int] = mapped_column(Integer, default=0)
    last_used_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Referral
    referred_by: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    referred_by_contact_id: Mapped[Optional[str]] = mapped_column(
        String(36), ForeignKey("contacts.id"), nullable=True
    )
    
    # Status
    is_approved: Mapped[bool] = mapped_column(Boolean, default=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
    
    # Relationships
    reviews: Mapped[list["VendorReview"]] = relationship(
        "VendorReview", back_populates="vendor", cascade="all, delete-orphan"
    )


class VendorReview(Base):
    """Review for a vendor."""
    
    __tablename__ = "vendor_reviews"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    vendor_id: Mapped[str] = mapped_column(String(36), ForeignKey("vendors.id"), index=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Review
    rating: Mapped[float] = mapped_column(Float)  # 1-5
    review_text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    service_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    service_description: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    # Relationships
    vendor: Mapped["Vendor"] = relationship("Vendor", back_populates="reviews")
