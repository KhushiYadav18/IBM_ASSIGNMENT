from __future__ import annotations

from datetime import datetime
import logging

from apscheduler.schedulers.background import BackgroundScheduler
from fastapi import FastAPI
from sqlmodel import select

from .db import engine
from sqlmodel import Session
from .models.models import Reminder, Assignment


logger = logging.getLogger("reminders")

_scheduler: BackgroundScheduler | None = None


def _send_due_reminders() -> None:
    now = datetime.now()
    with Session(engine) as db:
        due_reminders = db.exec(
            select(Reminder).where(Reminder.sent == False).where(Reminder.remind_at <= now)
        ).all()
        for reminder in due_reminders:
            assignment = db.get(Assignment, reminder.assignment_id)
            title = assignment.title if assignment else f"Assignment {reminder.assignment_id}"
            logger.info(f"[Reminder] {title} at {now.isoformat()} (scheduled {reminder.remind_at.isoformat()})")
            reminder.sent = True
        if due_reminders:
            db.commit()


def start_scheduler(app: FastAPI) -> None:
    global _scheduler
    if _scheduler:
        return
    _scheduler = BackgroundScheduler(timezone="Asia/Kolkata")
    _scheduler.add_job(_send_due_reminders, "interval", minutes=1, id="reminder_runner")
    _scheduler.start()


