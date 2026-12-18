"""API v1 router assembly."""

from fastapi import APIRouter

from app.api import admin, auth, cases, health, metrics, protocol_rules, reports

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(auth.router)
api_router.include_router(cases.router)
api_router.include_router(protocol_rules.router)
api_router.include_router(reports.router)
api_router.include_router(admin.router)
api_router.include_router(metrics.router)
