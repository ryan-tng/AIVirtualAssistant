"""Database models module initialization."""

from app.models.user import User, OAuthCredential
from app.models.email import Email, EmailAttachment
from app.models.calendar import CalendarEvent, Calendar
from app.models.asset import Asset, MaintenanceRecord
from app.models.staff import Staff, StaffMessage
from app.models.contact import Contact, ContactRelationship
from app.models.gift import Gift, GiftPreference
from app.models.vendor import Vendor, VendorReview
from app.models.transaction import Transaction, Bill, Receipt
from app.models.automation_rule import AutomationRule
from app.models.pending_action import PendingAction
from app.models.audit import AuditLog

__all__ = [
    "User",
    "OAuthCredential",
    "Email",
    "EmailAttachment",
    "CalendarEvent",
    "Calendar",
    "Asset",
    "MaintenanceRecord",
    "Staff",
    "StaffMessage",
    "Contact",
    "ContactRelationship",
    "Gift",
    "GiftPreference",
    "Vendor",
    "VendorReview",
    "Transaction",
    "Bill",
    "Receipt",
    "AutomationRule",
    "PendingAction",
    "AuditLog",
]
