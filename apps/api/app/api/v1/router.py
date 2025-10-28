"""Main API v1 Router"""

from fastapi import APIRouter

from app.api.v1.endpoints import auth, users, goals, planner, lessons, resources, quizzes, progress, srs, mcp

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(goals.router, prefix="/goals", tags=["Goals"])
api_router.include_router(planner.router, prefix="/planner", tags=["Planner"])
api_router.include_router(lessons.router, prefix="/lessons", tags=["Lessons"])
api_router.include_router(resources.router, prefix="/resources", tags=["Resources"])
api_router.include_router(quizzes.router, prefix="/quizzes", tags=["Quizzes"])
api_router.include_router(progress.router, prefix="/progress", tags=["Progress"])
api_router.include_router(srs.router, prefix="/srs", tags=["SRS"])
api_router.include_router(mcp.router, prefix="/mcp", tags=["MCP"])

