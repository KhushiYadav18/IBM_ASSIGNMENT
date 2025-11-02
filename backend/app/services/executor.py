from __future__ import annotations

from datetime import datetime, timedelta
from typing import Iterable

from sqlmodel import Session

from ..models.models import Assignment, Session as WorkSession, Reminder


def apply_plan(
    db: Session,
    assignment: Assignment,
    sessions: Iterable[tuple[datetime, datetime]],
    notification_lead_days: int = 2,
) -> None:
    # Insert sessions
    for start, end in sessions:
        db.add(WorkSession(assignment_id=assignment.id, start_time=start, end_time=end))

    # Create reminder a few days before due date and before first session
    lead = max(notification_lead_days, 1)
    remind_due = assignment.due_date - timedelta(days=lead)
    db.add(Reminder(assignment_id=assignment.id, remind_at=remind_due))

    # Before each session
    for start, _ in sessions:
        db.add(Reminder(assignment_id=assignment.id, remind_at=start - timedelta(hours=1)))

    db.commit()


