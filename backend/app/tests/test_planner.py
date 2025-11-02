from datetime import datetime, timedelta

from app.services.planner import generate_plan


def test_priority_bounds():
    now = datetime.now()
    due = now + timedelta(days=3)
    result = generate_plan(due, estimated_hours=8, weight=50, work_hours_per_day=2, working_days_csv="Mon,Wed,Fri", now=now)
    assert 0.0 <= result.priority_score <= 1.0
    assert len(result.sessions) >= 1


