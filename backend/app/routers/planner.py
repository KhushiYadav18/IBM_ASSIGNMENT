from __future__ import annotations

from datetime import datetime
from typing import List

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlmodel import Session

from ..db import get_session
from ..models.models import Assignment, Course, Settings
from .deps import get_current_user
from ..services.planner import generate_plan


router = APIRouter()


class PlanRequest(BaseModel):
    assignment_id: int


class PlannedSessionOut(BaseModel):
    start_time: datetime
    end_time: datetime


class PlanResponse(BaseModel):
    priority_score: float
    reasoning: str
    sessions: List[PlannedSessionOut]


@router.post("/plan", response_model=PlanResponse)
def plan_assignment(payload: PlanRequest, db: Session = Depends(get_session), user=Depends(get_current_user)):
    assignment = db.get(Assignment, payload.assignment_id)
    if not assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    course = db.get(Course, assignment.course_id)
    if not course or course.user_id != user.id:
        raise HTTPException(status_code=404, detail="Assignment not found")
    settings = db.query(Settings).filter(Settings.user_id == user.id).first()  # type: ignore
    if not settings:
        settings = Settings(user_id=user.id)
        db.add(settings)
        db.commit()
        db.refresh(settings)

    result = generate_plan(
        due_date=assignment.due_date,
        estimated_hours=assignment.estimated_hours,
        weight=assignment.weight,
        work_hours_per_day=settings.work_hours_per_day,
        working_days_csv=settings.working_days,
    )

    assignment.priority_score = result.priority_score
    db.add(assignment)
    db.commit()

    return PlanResponse(
        priority_score=result.priority_score,
        reasoning=result.reasoning,
        sessions=[PlannedSessionOut(start_time=s.start_time, end_time=s.end_time) for s in result.sessions],
    )


