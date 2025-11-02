from __future__ import annotations

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlmodel import Session

from ..db import get_session
from ..models.models import Settings
from .deps import get_current_user


router = APIRouter()


class SettingsUpdate(BaseModel):
    work_hours_per_day: float
    working_days: str
    notification_lead_days: int


@router.get("/")
def get_my_settings(db: Session = Depends(get_session), user=Depends(get_current_user)):
    settings = db.exec(
        # one-to-one
        # mypy note: sqlmodel relationship may be None
        # ensure record exists
        # fallback create if missing
        # kept simple
        # noqa: E501
        Session.get(db, Settings, user.id)
    )
    settings = db.query(Settings).filter(Settings.user_id == user.id).first()  # type: ignore
    if not settings:
        settings = Settings(user_id=user.id)
        db.add(settings)
        db.commit()
        db.refresh(settings)
    return settings


@router.put("/")
def update_my_settings(payload: SettingsUpdate, db: Session = Depends(get_session), user=Depends(get_current_user)):
    settings = db.query(Settings).filter(Settings.user_id == user.id).first()  # type: ignore
    if not settings:
        settings = Settings(user_id=user.id)
        db.add(settings)
    settings.work_hours_per_day = payload.work_hours_per_day
    settings.working_days = payload.working_days
    settings.notification_lead_days = payload.notification_lead_days
    db.commit()
    db.refresh(settings)
    return settings


