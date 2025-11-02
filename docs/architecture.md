## Architecture

### Backend
- FastAPI app (`app/main.py`) wires routers and starts APScheduler.
- SQLModel defines models: User, Course, Assignment, Session, Reminder, Settings.
- Services:
  - Planner: computes priority and proposes sessions.
  - Executor: writes sessions and schedules reminders.
- Routers: auth, courses, assignments, planner, executor, settings.

### Frontend
- Next.js with TailwindCSS.
- Dashboard page lists assignments and opens Planner modal; applies plan via API.
- Components: AssignmentCard, PlannerModal, CalendarView, ReminderList.

### Data Flow
1. User adds assignment (or from seed).
2. Frontend calls Planner endpoint.
3. User reviews plan → Apply → Executor stores to DB and reminders scheduled.
4. Scheduler prints simulated notifications when due.


