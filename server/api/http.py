from __future__ import annotations

from fastapi import APIRouter
from fastapi.responses import FileResponse

from shared.constants import WEB_DIR

router = APIRouter()


@router.get("/")
async def index() -> FileResponse:
    """
    Serve the browser application.
    """
    return FileResponse(WEB_DIR / "index.html")


@router.get("/health")
async def health() -> dict[str, str]:
    """
    Simple health endpoint.
    """
    return {"status": "ok"}