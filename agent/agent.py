from __future__ import annotations

import asyncio
import json

import websockets

from agent.capture import ScreenCapture
from agent.config_loader import config
from agent.input_controller import input_controller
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

        jpeg_bytes, _, _ = await asyncio.to_thread(
            capture.capture_frame
        )

        await websocket.send(jpeg_bytes)

        await asyncio.sleep(0.1)


# ----------------------------------------------------
# Incoming Commands
# ----------------------------------------------------

async def receive_messages(
    websocket: websockets.WebSocketClientProtocol,
) -> None:
    """
    Receive commands from the server.
    """

    logger.info("Command listener started.")

    while True:

        message = await websocket.recv()

        if isinstance(message, bytes):
            continue

        command = json.loads(message)

        logger.info("Received command: %s", command)

        input_controller.handle(command)


# ----------------------------------------------------
# Main Agent
# ----------------------------------------------------

async def run_agent() -> None:

    while True:

        try:

            logger.info("Connecting to server...")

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