from __future__ import annotations

import pyautogui

from shared.logger import get_logger

logger = get_logger("mouse")


class MouseController:
    """
    Executes mouse operations on the local machine.
    """

    def __init__(self) -> None:

        # Prevent pyautogui from adding a delay after every action.
        pyautogui.PAUSE = 0

        # Keep the failsafe enabled.
        # Moving the cursor to the top-left corner aborts automation.
        pyautogui.FAILSAFE = True

    def move(
        self,
        normalized_x: float,
        normalized_y: float,
    ) -> None:
        """
        Move the cursor using normalized coordinates.

        Parameters
        ----------
        normalized_x : float
            Value between 0 and 1.

        normalized_y : float
            Value between 0 and 1.
        """

        width, height = pyautogui.size()

        x = int(normalized_x * width)
        y = int(normalized_y * height)

        # Clamp just in case.
        x = max(0, min(x, width - 1))
        y = max(0, min(y, height - 1))

        pyautogui.moveTo(
            x,
            y,
            duration=0,
        )

        logger.debug(
            "Mouse moved to (%d, %d)",
            x,
            y,
        )


mouse = MouseController()