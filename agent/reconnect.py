from __future__ import annotations

import asyncio

from shared.constants import INITIAL_RECONNECT_DELAY


async def wait_before_retry() -> None:
    """
    Wait before reconnecting.

    This will become exponential backoff later.
    """
    await asyncio.sleep(INITIAL_RECONNECT_DELAY)