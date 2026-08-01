from __future__ import annotations

import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from server.api.websocket import router as websocket_router

from server.api.http import router as http_router
from shared.constants import (
    SERVER_HOST,
    SERVER_PORT,
    WEB_DIR,
)
from shared.logger import get_logger

logger = get_logger("server")

app = FastAPI(
    title="Remote Assistant",
    version="0.1.0",
)

# Serve CSS, JS and future assets
app.mount(
    "/static",
    StaticFiles(directory=WEB_DIR),
    name="static",
)

app.include_router(http_router)
app.include_router(websocket_router)


@app.on_event("startup")
async def startup_event() -> None:
    logger.info("FastAPI server started")


@app.on_event("shutdown")
async def shutdown_event() -> None:
    logger.info("FastAPI server stopped")


if __name__ == "__main__":
    uvicorn.run(
        "server.main:app",
        host=SERVER_HOST,
        port=SERVER_PORT,
        reload=True,
    )