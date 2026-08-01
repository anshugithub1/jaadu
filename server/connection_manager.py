from __future__ import annotations

from fastapi import WebSocket
from starlette.websockets import WebSocketState

from shared.logger import get_logger


class ConnectionManager:
    def __init__(self) -> None:

        self.logger = get_logger("connection_manager")

        self.browser: WebSocket | None = None
        self.agent: WebSocket | None = None

    # ==========================================================
    # Browser
    # ==========================================================

    async def connect_browser(
        self,
        websocket: WebSocket,
    ) -> None:

        await websocket.accept()

        self.browser = websocket

        self.logger.info("Browser connected")

        await websocket.send_json(
            {
                "type": "welcome",
                "message": "Browser connected successfully",
            }
        )

        if self.agent is not None:

            await websocket.send_json(
                {
                    "type": "agent_status",
                    "status": "online",
                }
            )

    def disconnect_browser(self) -> None:

        self.logger.info("Browser disconnected")

        self.browser = None

    # ==========================================================
    # Agent
    # ==========================================================

    async def connect_agent(
        self,
        websocket: WebSocket,
    ) -> None:

        await websocket.accept()

        self.agent = websocket

        self.logger.info("Agent connected")

        if self.browser is not None:

            await self.browser.send_json(
                {
                    "type": "agent_status",
                    "status": "online",
                }
            )

    def disconnect_agent(self) -> None:

        self.logger.info("Agent disconnected")

        self.agent = None

    # ==========================================================
    # Browser Messages
    # ==========================================================

    async def handle_browser_message(
        self,
        message: dict,
    ) -> None:

        self.logger.debug(
            "Browser -> %s",
            message,
        )

        message_type = message.get("type")

        # Initial handshake

        if message_type == "hello":

            if self.browser is not None:

                await self.browser.send_json(
                    {
                        "type": "hello_ack",
                        "message": "Hello received.",
                    }
                )

            return

        # Everything else is forwarded to the agent.

        if self.agent is None:
            return

        if self.agent.client_state != WebSocketState.CONNECTED:
            return

        await self.agent.send_json(message)

    # ==========================================================
    # Agent Messages
    # ==========================================================

    async def handle_agent_message(
        self,
        message: dict,
    ) -> None:

        self.logger.debug(
            "Agent -> %s",
            message,
        )

    # ==========================================================
    # Screen Frames
    # ==========================================================

    async def handle_agent_frame(
        self,
        frame: bytes,
    ) -> None:

        if self.browser is None:
            return

        if self.browser.client_state != WebSocketState.CONNECTED:
            return

        await self.browser.send_bytes(frame)


connection_manager = ConnectionManager()