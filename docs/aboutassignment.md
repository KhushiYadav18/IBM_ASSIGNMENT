## Assignment Deadline Tracker & Planner

This project helps students manage assignments by planning study sessions, prioritizing work, and scheduling reminders.

### Stack
- Backend: FastAPI + SQLModel + APScheduler
- Frontend: Next.js (TypeScript) + TailwindCSS
- Database: PostgreSQL (dev defaults to SQLite)

### Quickstart (Dev)
1. Backend
   - `pip install -r backend/requirements.txt`
   - `uvicorn app.main:app --reload --app-dir backend`
   - Optional seed: `python -m app.seed --module backend`
2. Frontend
   - `cd frontend && npm i`
   - `npm run dev` (open http://localhost:3000)

Set `NEXT_PUBLIC_API_BASE` to your backend URL if not localhost.

### Features
- JWT auth (signup/login)
- CRUD for courses/assignments
- Planner endpoint that returns sessions, priority score, reasoning
- Executor endpoint to store sessions and schedule reminders
- Background reminder runner prints simulated notifications
- Next.js dashboard shows assignments and planner modal


