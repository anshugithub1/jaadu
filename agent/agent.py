from __future__ import annotations

import asyncio
import json

import websockets

from agent.capture import ScreenCapture
from agent.config_loader import config
from agent.reconnect import wait_before_retry
from shared.logger import get_logger

logger = get_logger("agent")

SERVER_URI = f"{config.server_url}/ws/agent"

capture = ScreenCapture()


# ----------------------------------------------------
# Screen Streaming
# ----------------------------------------------------

async def send_frames(
    websocket: websockets.WebSocketClientProtocol,
) -> None:
    """
    Continuously capture and send JPEG frames.
    """

    logger.info("Frame streaming started.")

    while True:

        frame, _, _ = capture.capture_frame()

        await websocket.send(frame)

        await asyncio.sleep(0.1)


# ----------------------------------------------------
# Incoming Commands
# ----------------------------------------------------

async def receive_messages(
    websocket: websockets.WebSocketClientProtocol,
) -> None:
    """
    Receive commands from the server.

    Mouse control will be implemented here.
    """

    logger.info("Command listener started.")

    while True:

        message = await websocket.recv()

        # At the moment only JSON messages exist.

        if isinstance(message, bytes):
            continue

        data = json.loads(message)

        logger.info(
            "Received command: %s",
            data,
        )

        # Mouse handling will be added here.


# ----------------------------------------------------
# Main Agent
# ----------------------------------------------------

async def run_agent() -> None:

    while True:

        try:

            logger.info(
                "Connecting to server..."
            )

            async with websockets.connect(
                SERVER_URI,
                max_size=None,
            ) as websocket:

                logger.info("Connected.")

                await websocket.send(
                    json.dumps(
                        {
                            "type": "agent_hello",
                        }
                    )
                )

                await asyncio.gather(
                    send_frames(websocket),
                    receive_messages(websocket),
                )

        except Exception:

            logger.exception(
                "Agent connection failed."
            )

            logger.info(
                "Reconnecting in 1 second..."
            )

            await wait_before_retry()


if __name__ == "__main__":
    asyncio.run(run_agent())