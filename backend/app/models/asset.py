"""Asset and maintenance models."""

from datetime import datetime, date
from typing import Optional
from sqlalchemy import String, Boolean, DateTime, Text, ForeignKey, Float, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Asset(Base):
    """Asset model for properties, vehicles, boats, etc."""
    
    __tablename__ = "assets"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Asset info
    name: Mapped[str] = mapped_column(String(255))
    asset_type: Mapped[str] = mapped_column(String(50))  # property, vehicle, boat, aircraft, other
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Location/identification
    address: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # Encrypted
    make: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    model: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    year: Mapped[Optional[int]] = mapped_column(nullable=True)
    vin_or_serial: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)  # Encrypted
    license_plate: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    
    # Value tracking
    purchase_price: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    current_value: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    purchase_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Insurance
    insurance_provider: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    insurance_policy_number: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)  # Encrypted
    insurance_expiry: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Warranty
    warranty_expiry: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    warranty_provider: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    # Status
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
    
    # Relationships
    maintenance_records: Mapped[list["MaintenanceRecord"]] = relationship(
        "MaintenanceRecord", back_populates="asset", cascade="all, delete-orphan"
    )


class MaintenanceRecord(Base):
    """Maintenance record for assets."""
    
    __tablename__ = "maintenance_records"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    asset_id: Mapped[str] = mapped_column(String(36), ForeignKey("assets.id"), index=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Maintenance info
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    maintenance_type: Mapped[str] = mapped_column(String(50))  # routine, repair, inspection, seasonal
    
    # Vendor
    vendor_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("vendors.id"), nullable=True)
    vendor_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    # Cost
    cost: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    receipt_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    
    # Dates
    service_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    next_service_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Status
    status: Mapped[str] = mapped_column(String(50), default="scheduled")  # scheduled, completed, cancelled
    is_reminder_set: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # AI extraction
    extracted_from_email_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    # Relationships
    asset: Mapped["Asset"] = relationship("Asset", back_populates="maintenance_records")
