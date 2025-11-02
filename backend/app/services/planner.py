from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import List


@dataclass
class PlannedSession:
    start_time: datetime
    end_time: datetime


@dataclass
class PlanResult:
    priority_score: float
    reasoning: str
    sessions: List[PlannedSession]


def compute_priority(due_date: datetime, estimated_hours: float, weight: float, now: datetime) -> float:
    days_left = max((due_date - now).days, 0)
    urgency = 1 - min(days_left / 30.0, 1.0)
    score = 0.5 * urgency + 0.3 * min(estimated_hours / 10.0, 1.0) + 0.2 * min(weight / 100.0, 1.0)
    return max(0.0, min(score, 1.0))


def plan_sessions(
    now: datetime,
    due_date: datetime,
    estimated_hours: float,
    work_hours_per_day: float,
    working_days: list[str],
) -> List[PlannedSession]:
    sessions: List[PlannedSession] = []
    if estimated_hours <= 0 or now >= due_date:
        return sessions

    # Distribute evenly until due_date respecting user's daily capacity and working days
    remaining = estimated_hours
    cursor = now.replace(minute=0, second=0, microsecond=0)

    # Start earlier for high effort or short deadlines
    # We implement by avoiding gaps: schedule every available day
    while cursor < due_date and remaining > 0:
        weekday = cursor.strftime("%a")
        if weekday in working_days:
            # Assume sessions start at 18:00 local by default for students; keep simple
            start = cursor.replace(hour=18)
            end = start + timedelta(hours=min(work_hours_per_day, remaining))
            # Ensure end does not exceed due_date
            if end > due_date:
                end = due_date
            if end > start:
                sessions.append(PlannedSession(start_time=start, end_time=end))
                remaining -= (end - start).total_seconds() / 3600.0
        cursor += timedelta(days=1)
    return sessions


def build_reasoning(priority: float, due_date: datetime, estimated_hours: float, weight: float, now: datetime) -> str:
    days_left = max((due_date - now).days, 0)
    return (
        f"Priority {priority:.2f} because there are {days_left} days left, "
        f"estimated effort is {estimated_hours:.1f} hours, and weight is {weight:.0f}%. "
        "Higher urgency with fewer days left and higher effort/weight."
    )


def generate_plan(
    due_date: datetime,
    estimated_hours: float,
    weight: float,
    work_hours_per_day: float,
    working_days_csv: str,
    now: datetime | None = None,
) -> PlanResult:
    now = now or datetime.now()
    working_days = [d.strip() for d in working_days_csv.split(",") if d.strip()]

    priority = compute_priority(due_date, estimated_hours, weight, now)
    sessions = plan_sessions(now, due_date, estimated_hours, work_hours_per_day, working_days)
    reasoning = build_reasoning(priority, due_date, estimated_hours, weight, now)
    return PlanResult(priority_score=priority, reasoning=reasoning, sessions=sessions)


