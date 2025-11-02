from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import auth, courses, assignments, planner, executor, settings
from .db import init_db
from .scheduler import start_scheduler


def create_app() -> FastAPI:
    app = FastAPI(title="Assignment Planner API", version="0.1.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
    app.include_router(courses.router, prefix="/api/courses", tags=["courses"])
    app.include_router(assignments.router, prefix="/api/assignments", tags=["assignments"])
    app.include_router(planner.router, prefix="/api/planner", tags=["planner"])
    app.include_router(executor.router, prefix="/api/executor", tags=["executor"])
    app.include_router(settings.router, prefix="/api/settings", tags=["settings"])

    @app.on_event("startup")
    async def on_startup() -> None:
        init_db()
        start_scheduler(app)

    return app


app = create_app()


