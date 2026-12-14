# Checkpoint Score Management System

A web-based checkpoint scoring system with a live scoreboard, referee dashboard, automated leaderboard, and competition data export.

## Project Overview

The system allows referees to manage team checkpoint progress and penalties while displaying the currently selected team's score on a public scoreboard.

All participating teams' records are stored in a database until the competition ends.

## Technology Stack

- Python 3.13
- FastAPI
- Uvicorn
- SQLAlchemy 2.x
- SQLite
- Pydantic

## Current Project Structure

```text
checkpoint-score-system/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── test_database.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── team.py
│   │   ├── checkpoint.py
│   │   ├── penalty.py
│   │   ├── referee.py
│   │   ├── active_team.py
│   │   └── activity.py
│   │
│   ├── routes/
│   ├── schemas/
│   ├── services/
│   └── utils/
│
├── database/
│   └── checkpoint.db
│
└── README.md
```

## Database Design

The application currently has six SQLAlchemy models:

1. Teams
2. Checkpoints
3. Penalties
4. Referees
5. Active Team
6. Activity History

### Database Relationships

- Each team has five checkpoint records.
- Each team can have multiple penalty records.
- The active-team record identifies the globally selected team.
- Activity history records referee actions.
- Foreign keys connect related records.

## Current Implementation Status

- [x] Python virtual environment setup
- [x] FastAPI installation
- [x] Initial FastAPI application
- [x] Project backend structure
- [x] SQLite database connection
- [x] SQLAlchemy configuration
- [x] Six database models
- [x] Model registration
- [x] SQLite foreign-key enforcement
- [x] Sample team registration
- [x] Five checkpoint records per sample team
- [x] Database read and create operations

## Sample Database Test

The initial database test successfully created:

- 2 sample teams
- 10 checkpoint records

## Running the Backend

Activate the virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install "fastapi[standard]" sqlalchemy
```

Start the application:

```powershell
python -m uvicorn backend.main:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## Upcoming Development

- Team management APIs
- Checkpoint completion logic
- Penalty management APIs
- Referee authentication
- Active-team management
- Public live scoreboard
- Automated leaderboard
- Excel and CSV exports
- Testing and deployment