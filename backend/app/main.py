"""
AI Virtual Assistant - FastAPI Application Entry Point

A premium AI-powered virtual assistant for high-net-worth individuals.
Handles email, calendar, household logistics, finances, CRM, and automation.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware

from app.config import settings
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
from app.api.websocket import websocket_router
from app.database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler for startup and shutdown events."""
    # Startup
    print(f"Starting {settings.app_name} v{settings.app_version}")
    print(f"Environment: {settings.environment}")
    
    # Initialize database
    await init_db()
    
    yield
    
    # Shutdown
    print("Shutting down...")


# Create FastAPI application
app = FastAPI(
    title=settings.app_name,
    description="""
    ## AI Virtual Assistant API
    
    A comprehensive AI-powered virtual assistant for high-net-worth individuals.
    
    ### Features
    - **Email Management**: Smart filtering, auto-responses, urgency detection
    - **Calendar & Scheduling**: Multi-calendar sync with conflict prevention
    - **Household Logistics**: Asset tracking, staff coordination
    - **Financial Operations**: Bill aggregation, expense tracking
    - **Personal CRM**: Relationship management, gift intelligence
    - **Vendor Vetting**: Approved provider network
    - **Automation Engine**: Rule-based task automation with approval workflows
    
    ### Security
    - All sensitive data is masked before LLM processing
    - Field-level encryption for financial data
    - Comprehensive audit logging
    """,
    version=settings.app_version,
    lifespan=lifespan,
    docs_url="/docs" if settings.debug else None,
    redoc_url="/redoc" if settings.debug else None,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add Gzip compression
app.add_middleware(GZipMiddleware, minimum_size=1000)

# Include API routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(email.router, prefix="/api/email", tags=["Email"])
app.include_router(calendar.router, prefix="/api/calendar", tags=["Calendar"])
app.include_router(tasks.router, prefix="/api/tasks", tags=["Tasks"])
app.include_router(household.router, prefix="/api/household", tags=["Household"])
app.include_router(finance.router, prefix="/api/finance", tags=["Finance"])
app.include_router(contacts.router, prefix="/api/contacts", tags=["Contacts/CRM"])
app.include_router(vendors.router, prefix="/api/vendors", tags=["Vendors"])
app.include_router(automations.router, prefix="/api/automations", tags=["Automations"])
app.include_router(chat.router, prefix="/api/chat", tags=["AI Chat"])
app.include_router(websocket_router, prefix="/ws", tags=["WebSocket"])


@app.get("/")
async def root():
    """Root endpoint - API health check."""
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "status": "healthy",
        "environment": settings.environment,
    }


@app.get("/health")
async def health_check():
    """Health check endpoint for load balancers."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
    )
