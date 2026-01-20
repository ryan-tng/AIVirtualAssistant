# AI Virtual Assistant

A premium AI-powered virtual assistant for high-net-worth individuals. Automates daily admin tasks, manages household logistics, handles finances, and maintains relationships.

## Features

### Administrative Engine
- **Email Management**: AI-powered filtering, auto-responses, urgency detection
- **Calendar Sync**: Multi-calendar integration with family event blocking
- **Task Management**: AI task extraction and delegation to staff

### Lifestyle & Household Logistics
- **Asset Tracking**: Properties, vehicles, boats with maintenance scheduling
- **Staff Coordination**: Route tasks to household staff via natural language
- **Maintenance AI**: Auto-schedule services from invoice data

### Financial Operations
- **Bill Aggregation**: All bills in one place with approval workflows
- **Receipt Extraction**: OCR-powered expense tracking from emails
- **Anomaly Detection**: Flag unusual charges and forgotten subscriptions

### Personal CRM
- **Gift Intelligence**: Track birthdays, preferences, gift history
- **Follow-up Engine**: AI suggests thank-you notes and follow-ups
- **Relationship Scoring**: Track engagement with VIP contacts

### Security & Privacy
- **Data Masking**: Sensitive data (SSN, bank accounts) never reaches the LLM
- **Field Encryption**: Financial data encrypted at rest
- **Audit Logging**: Complete trail of all AI actions

## Tech Stack

- **Backend**: Python 3.11+, FastAPI, SQLAlchemy, Celery
- **Frontend**: Next.js 14, TypeScript, TailwindCSS
- **Database**: PostgreSQL 15
- **Cache**: Redis
- **AI**: OpenAI GPT-4
- **Integrations**: Google/Microsoft OAuth, Plaid, Twilio

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Node.js 20+ (for local frontend development)
- Python 3.11+ (for local backend development)

### Quick Start with Docker

1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd AIVirtualAssistant
   ```

2. Copy environment variables:
   ```bash
   cp .env.example .env
   ```

3. Edit `.env` with your API keys:
   - OpenAI API key
   - Google OAuth credentials
   - Microsoft OAuth credentials
   - (Optional) Plaid, Twilio, AWS credentials

4. Start all services:
   ```bash
   docker-compose up -d
   ```

5. Access the application:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

### Local Development

#### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

#### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Project Structure

```
AIVirtualAssistant/
├── backend/
│   ├── app/
│   │   ├── api/routes/       # API endpoints
│   │   ├── models/           # Database models
│   │   ├── services/         # Business logic
│   │   ├── security/         # Encryption & masking
│   │   └── integrations/     # External APIs
│   └── requirements.txt
├── frontend/
│   ├── app/                  # Next.js App Router
│   ├── components/           # React components
│   └── lib/                  # Utilities & API client
├── docker-compose.yml
└── .env.example
```

## API Documentation

When running locally with DEBUG=true, API documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Security Notes

1. **Data Masking**: All sensitive data is masked before being sent to OpenAI:
   - Bank account numbers → `[BANK_ACCOUNT_1]`
   - SSN → `[SSN_1]`
   - Addresses → `[ADDRESS_1]`

2. **Encryption**: Sensitive fields are encrypted at rest using Fernet symmetric encryption.

3. **Audit Logging**: All AI actions are logged with timestamps for compliance.

## License

Private - All rights reserved.
