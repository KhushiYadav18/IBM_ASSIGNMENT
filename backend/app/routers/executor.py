from __future__ import annotations

from datetime import datetime
from typing import List

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlmodel import Session

from ..db import get_session
from ..models.models import Assignment, Course, Settings
from ..services.executor import apply_plan
from .deps import get_current_user


router = APIRouter()


class ApplySession(BaseModel):
    start_time: datetime
    end_time: datetime


class ApplyRequest(BaseModel):
    assignment_id: int
    sessions: List[ApplySession]


@router.post("/apply")
def apply(payload: ApplyRequest, db: Session = Depends(get_session), user=Depends(get_current_user)):
    assignment = db.get(Assignment, payload.assignment_id)
    if not assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    course = db.get(Course, assignment.course_id)
    if not course or course.user_id != user.id:
        raise HTTPException(status_code=404, detail="Assignment not found")
    settings = db.query(Settings).filter(Settings.user_id == user.id).first()  # type: ignore
    lead_days = settings.notification_lead_days if settings else 2
    apply_plan(
        db,
        assignment,
        ((s.start_time, s.end_time) for s in payload.sessions),
        notification_lead_days=lead_days,
    )
    return {"ok": True}


