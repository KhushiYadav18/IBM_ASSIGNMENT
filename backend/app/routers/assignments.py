from __future__ import annotations

from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlmodel import select
from sqlmodel import Session

from ..db import get_session
from ..models.models import Assignment, Course
from .deps import get_current_user


router = APIRouter()


class AssignmentCreate(BaseModel):
    course_id: int
    title: str
    due_date: datetime
    estimated_hours: float
    weight: float = 0


@router.get("/")
def list_assignments(db: Session = Depends(get_session), user=Depends(get_current_user)):
    q = (
        select(Assignment)
        .join(Course, Assignment.course_id == Course.id)
        .where(Course.user_id == user.id)
    )
    return db.exec(q).all()


@router.post("/")
def create_assignment(payload: AssignmentCreate, db: Session = Depends(get_session), user=Depends(get_current_user)):
    course = db.get(Course, payload.course_id)
    if not course or course.user_id != user.id:
        raise HTTPException(status_code=404, detail="Course not found")
    a = Assignment(
        course_id=payload.course_id,
        title=payload.title,
        due_date=payload.due_date,
        estimated_hours=payload.estimated_hours,
        weight=payload.weight,
    )
    db.add(a)
    db.commit()
    db.refresh(a)
    return a


@router.get("/{assignment_id}")
def get_assignment(assignment_id: int, db: Session = Depends(get_session), user=Depends(get_current_user)):
    a = db.get(Assignment, assignment_id)
    if not a:
        raise HTTPException(status_code=404, detail="Not found")
    course = db.get(Course, a.course_id)
    if course.user_id != user.id:
        raise HTTPException(status_code=404, detail="Not found")
    return a


