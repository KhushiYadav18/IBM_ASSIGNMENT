from __future__ import annotations

from datetime import datetime
from typing import Optional

from sqlmodel import SQLModel, Field, Relationship


class User(SQLModel, table=True):
    __tablename__ = "users"
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True)
    password_hash: str
    timezone: str = Field(default="Asia/Kolkata")

    courses: list[Course] = Relationship(back_populates="user")  # type: ignore[name-defined]
    settings: Optional[Settings] = Relationship(back_populates="user")  # type: ignore[name-defined]


class Course(SQLModel, table=True):
    __tablename__ = "courses"
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id")
    name: str
    instructor: Optional[str] = None

    user: User = Relationship(back_populates="courses")  # type: ignore[name-defined]
    assignments: list[Assignment] = Relationship(back_populates="course")  # type: ignore[name-defined]


class Assignment(SQLModel, table=True):
    __tablename__ = "assignments"
    id: Optional[int] = Field(default=None, primary_key=True)
    course_id: int = Field(foreign_key="courses.id")
    title: str
    due_date: datetime
    estimated_hours: float
    weight: float = 0.0
    status: str = Field(default="pending")
    priority_score: Optional[float] = None

    course: Course = Relationship(back_populates="assignments")  # type: ignore[name-defined]
    sessions: list[Session] = Relationship(back_populates="assignment")  # type: ignore[name-defined]
    reminders: list[Reminder] = Relationship(back_populates="assignment")  # type: ignore[name-defined]


class Session(SQLModel, table=True):
    __tablename__ = "sessions"
    id: Optional[int] = Field(default=None, primary_key=True)
    assignment_id: int = Field(foreign_key="assignments.id")
    start_time: datetime
    end_time: datetime
    completed: bool = False

    assignment: Assignment = Relationship(back_populates="sessions")  # type: ignore[name-defined]


class Reminder(SQLModel, table=True):
    __tablename__ = "reminders"
    id: Optional[int] = Field(default=None, primary_key=True)
    assignment_id: int = Field(foreign_key="assignments.id")
    remind_at: datetime
    sent: bool = False

    assignment: Assignment = Relationship(back_populates="reminders")  # type: ignore[name-defined]


class Settings(SQLModel, table=True):
    __tablename__ = "settings"
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id")
    work_hours_per_day: float = 3.0
    working_days: str = Field(default="Mon,Tue,Wed,Thu,Fri")
    notification_lead_days: int = 2

    user: User = Relationship(back_populates="settings")  # type: ignore[name-defined]


