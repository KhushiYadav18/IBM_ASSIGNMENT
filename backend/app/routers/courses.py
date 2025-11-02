from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlmodel import select
from sqlmodel import Session

from ..db import get_session
from ..models.models import Course
from .deps import get_current_user


router = APIRouter()


class CourseCreate(BaseModel):
    name: str
    instructor: str | None = None


@router.get("/")
def list_courses(db: Session = Depends(get_session), user=Depends(get_current_user)):
    return db.exec(select(Course).where(Course.user_id == user.id)).all()


@router.post("/")
def create_course(payload: CourseCreate, db: Session = Depends(get_session), user=Depends(get_current_user)):
    course = Course(user_id=user.id, name=payload.name, instructor=payload.instructor)
    db.add(course)
    db.commit()
    db.refresh(course)
    return course


@router.delete("/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_session), user=Depends(get_current_user)):
    course = db.get(Course, course_id)
    if not course or course.user_id != user.id:
        raise HTTPException(status_code=404, detail="Course not found")
    db.delete(course)
    db.commit()
    return {"ok": True}


