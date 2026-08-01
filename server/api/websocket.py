from __future__ import annotations

import json

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from server.connection_manager import connection_manager

router = APIRouter()


# ------------------------------------------------------------
# Browser WebSocket
# ------------------------------------------------------------

@router.websocket("/ws/browser")
async def browser_socket(
    websocket: WebSocket,
) -> None:

    await connection_manager.connect_browser(websocket)

    try:

        while True:

            message = await websocket.receive_json()

            await connection_manager.handle_browser_message(message)

    except WebSocketDisconnect:

        connection_manager.disconnect_browser()


# ------------------------------------------------------------
# Agent WebSocket
# ------------------------------------------------------------

@router.websocket("/ws/agent")
async def agent_socket(
    websocket: WebSocket,
) -> None:

    await connection_manager.connect_agent(websocket)

    try:

        while True:

            message = await websocket.receive()

            # ---------------- JSON ----------------

            if (
                message.get("text") is not None
            ):

                data = json.loads(
                    message["text"]
                )

                await connection_manager.handle_agent_message(
                    data
                )

            # ---------------- Binary ----------------

            elif (
                message.get("bytes") is not None
            ):

                await connection_manager.handle_agent_frame(
                    message["bytes"]
                )

    except WebSocketDisconnect:

        connection_manager.disconnect_agent()