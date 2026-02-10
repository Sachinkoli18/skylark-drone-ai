# Drone Operations Coordinator AI Agent

This project implements an AI-assisted operations coordinator for managing drone pilots, missions, and fleet inventory.

## Features
- Conversational interface for operations queries
- Live Google Sheets integration (2-way sync)
- Pilot availability and status management
- Drone inventory and maintenance tracking
- Conflict detection and priority-based reassignment suggestions

## Tech Stack
- FastAPI (Python)
- Google Sheets API
- Vanilla HTML/CSS/JS UI
- Replit hosting

## Data Source
The system uses a client-provided Google Sheet as the single source of truth.
All reads and pilot status updates are performed in real time using a service account.

## Run Locally
```bash
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
