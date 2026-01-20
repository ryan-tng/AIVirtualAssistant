"""
Household management routes.
Handles assets (properties, vehicles), staff coordination, and maintenance tracking.
"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from app.database import get_db

router = APIRouter()


# ==================== Assets ====================

@router.get("/assets")
async def list_assets(
    asset_type: Optional[str] = None,  # property, vehicle, boat, aircraft, other
    db: AsyncSession = Depends(get_db),
):
    """List all tracked assets."""
    # TODO: Implement asset listing
    return {"message": "List assets - to be implemented", "assets": []}


@router.get("/assets/{asset_id}")
async def get_asset(asset_id: str, db: AsyncSession = Depends(get_db)):
    """Get details of a specific asset."""
    # TODO: Implement get asset
    return {"message": "Get asset - to be implemented"}


@router.post("/assets")
async def create_asset(db: AsyncSession = Depends(get_db)):
    """Add a new asset to track."""
    # TODO: Implement create asset
    return {"message": "Create asset - to be implemented"}


@router.put("/assets/{asset_id}")
async def update_asset(asset_id: str, db: AsyncSession = Depends(get_db)):
    """Update asset details."""
    # TODO: Implement update asset
    return {"message": "Update asset - to be implemented"}


@router.delete("/assets/{asset_id}")
async def delete_asset(asset_id: str, db: AsyncSession = Depends(get_db)):
    """Remove an asset from tracking."""
    # TODO: Implement delete asset
    return {"message": "Delete asset - to be implemented"}


# ==================== Maintenance ====================

@router.get("/assets/{asset_id}/maintenance")
async def list_maintenance(asset_id: str, db: AsyncSession = Depends(get_db)):
    """List maintenance history and upcoming maintenance for an asset."""
    # TODO: Implement maintenance listing
    return {"message": "List maintenance - to be implemented", "maintenance": []}


@router.post("/assets/{asset_id}/maintenance")
async def schedule_maintenance(asset_id: str, db: AsyncSession = Depends(get_db)):
    """Schedule a maintenance task for an asset."""
    # TODO: Implement schedule maintenance
    return {"message": "Schedule maintenance - to be implemented"}


@router.get("/maintenance/upcoming")
async def upcoming_maintenance(
    days: int = 30,
    db: AsyncSession = Depends(get_db),
):
    """Get all upcoming maintenance across all assets."""
    # TODO: Implement upcoming maintenance
    return {"message": "Upcoming maintenance - to be implemented", "items": []}


# ==================== Staff ====================

@router.get("/staff")
async def list_staff(
    role: Optional[str] = None,  # housekeeper, nanny, driver, chef, gardener, etc.
    db: AsyncSession = Depends(get_db),
):
    """List all domestic staff members."""
    # TODO: Implement staff listing
    return {"message": "List staff - to be implemented", "staff": []}


@router.get("/staff/{staff_id}")
async def get_staff(staff_id: str, db: AsyncSession = Depends(get_db)):
    """Get details of a specific staff member."""
    # TODO: Implement get staff
    return {"message": "Get staff - to be implemented"}


@router.post("/staff")
async def add_staff(db: AsyncSession = Depends(get_db)):
    """Add a new staff member."""
    # TODO: Implement add staff
    return {"message": "Add staff - to be implemented"}


@router.put("/staff/{staff_id}")
async def update_staff(staff_id: str, db: AsyncSession = Depends(get_db)):
    """Update staff member details."""
    # TODO: Implement update staff
    return {"message": "Update staff - to be implemented"}


@router.delete("/staff/{staff_id}")
async def remove_staff(staff_id: str, db: AsyncSession = Depends(get_db)):
    """Remove a staff member."""
    # TODO: Implement remove staff
    return {"message": "Remove staff - to be implemented"}


@router.post("/staff/{staff_id}/message")
async def message_staff(
    staff_id: str,
    message: str,
    urgent: bool = False,
    db: AsyncSession = Depends(get_db),
):
    """
    Send a message to a staff member via SMS/WhatsApp.
    Used for task routing like "Tell the driver I'm landing early".
    """
    # TODO: Implement staff messaging via Twilio
    return {"message": "Message sent - to be implemented"}


@router.get("/staff/{staff_id}/schedule")
async def get_staff_schedule(staff_id: str, db: AsyncSession = Depends(get_db)):
    """Get a staff member's schedule."""
    # TODO: Implement staff schedule
    return {"message": "Staff schedule - to be implemented", "schedule": []}
