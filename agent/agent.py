from __future__ import annotations

import asyncio
import json

import websockets

from agent.capture import ScreenCapture
from agent.config_loader import config
from agent.reconnect import wait_before_retry
from shared.logger import get_logger

logger = get_logger("agent")

capture = ScreenCapture()

SERVER_URI = f"{config.server_url}/ws/agent"


async def run_agent() -> None:
    """
    Main agent loop.

    Keeps trying to reconnect whenever the connection is lost.
    """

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
                            "type": "agent_hello"
                        }
                    )
                )

                logger.info("Streaming started.")

                while True:

                    frame, _, _ = capture.capture_frame()

                    await websocket.send(frame)

                    await asyncio.sleep(0.1)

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