"""Financial transaction models."""

from datetime import datetime, date
from typing import Optional
from sqlalchemy import String, Boolean, DateTime, Text, ForeignKey, Float, Date
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Transaction(Base):
    """Bank transaction from Plaid."""
    
    __tablename__ = "transactions"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Plaid info
    plaid_transaction_id: Mapped[str] = mapped_column(String(255), unique=True)
    plaid_account_id: Mapped[str] = mapped_column(String(255))
    
    # Transaction details
    amount: Mapped[float] = mapped_column(Float)
    currency: Mapped[str] = mapped_column(String(10), default="USD")
    date: Mapped[date] = mapped_column(Date, index=True)
    
    # Merchant
    merchant_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    merchant_category: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # Categorization
    category: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)  # AI or Plaid category
    subcategory: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    is_tax_deductible: Mapped[bool] = mapped_column(Boolean, default=False)
    tax_category: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # Status
    is_pending: Mapped[bool] = mapped_column(Boolean, default=False)
    is_anomaly: Mapped[bool] = mapped_column(Boolean, default=False)
    anomaly_reason: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    # Notes
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Bill(Base):
    """Bill to be paid."""
    
    __tablename__ = "bills"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Vendor/payee
    vendor_name: Mapped[str] = mapped_column(String(255))
    vendor_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("vendors.id"), nullable=True)
    
    # Bill details
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    amount: Mapped[float] = mapped_column(Float)
    currency: Mapped[str] = mapped_column(String(10), default="USD")
    
    # Dates
    due_date: Mapped[date] = mapped_column(Date, index=True)
    invoice_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Status
    status: Mapped[str] = mapped_column(String(50), default="pending")  # pending, approved, paid, overdue
    paid_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    paid_amount: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    # Automation
    auto_pay_eligible: Mapped[bool] = mapped_column(Boolean, default=False)
    requires_approval: Mapped[bool] = mapped_column(Boolean, default=True)
    
    # Source
    extracted_from_email_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    receipt_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("receipts.id"), nullable=True)
    
    # Categorization
    category: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    is_recurring: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )


class Receipt(Base):
    """Extracted receipt/invoice."""
    
    __tablename__ = "receipts"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    
    # Source
    source_type: Mapped[str] = mapped_column(String(50))  # email, upload, scan
    source_email_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    
    # Vendor
    vendor_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    vendor_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("vendors.id"), nullable=True)
    
    # Receipt details
    total_amount: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    tax_amount: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    currency: Mapped[str] = mapped_column(String(10), default="USD")
    receipt_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Line items (JSON array)
    line_items: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Categorization
    category: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    is_tax_deductible: Mapped[bool] = mapped_column(Boolean, default=False)
    tax_category: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # Maintenance tracking (if receipt is for asset maintenance)
    related_asset_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("assets.id"), nullable=True)
    next_service_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Storage
    s3_key: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # OCR data
    ocr_raw_text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    ocr_confidence: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    # Notes
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
