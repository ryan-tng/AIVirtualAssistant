"""API Routes module initialization."""

from app.api.routes import (
    auth,
    email,
    calendar,
    tasks,
    household,
    finance,
    contacts,
    vendors,
    automations,
    chat,
)

__all__ = [
    "auth",
    "email",
    "calendar",
    "tasks",
    "household",
    "finance",
    "contacts",
    "vendors",
    "automations",
    "chat",
]
