from datetime import datetime, timedelta

from sqlmodel import Session

from .db import engine, init_db
from .models.models import User, Course, Assignment, Settings
from passlib.context import CryptContext


pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")


def run():
    init_db()
    with Session(engine) as db:
        user = User(email="demo@example.com", password_hash=pwd.hash("demo"))
        db.add(user)
        db.commit()
        db.refresh(user)
        db.add(Settings(user_id=user.id))
        db.commit()

        math = Course(user_id=user.id, name="Mathematics", instructor="Dr. Rao")
        cs = Course(user_id=user.id, name="Computer Science", instructor="Prof. Gupta")
        db.add(math)
        db.add(cs)
        db.commit()
        db.refresh(math)
        db.refresh(cs)

        a1 = Assignment(course_id=math.id, title="Algebra HW", due_date=datetime.utcnow() + timedelta(days=4), estimated_hours=6, weight=20)
        a2 = Assignment(course_id=cs.id, title="Project Proposal", due_date=datetime.utcnow() + timedelta(days=10), estimated_hours=12, weight=40)
        db.add(a1)
        db.add(a2)
        db.commit()
        print("Seeded demo user and sample data.")


if __name__ == "__main__":
    run()


