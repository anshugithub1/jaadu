from __future__ import annotations

import pyautogui

from shared.logger import get_logger

logger = get_logger("input")


class InputController:
    """
    Executes all local mouse input.
    """

    def __init__(self) -> None:

        pyautogui.PAUSE = 0
        pyautogui.FAILSAFE = True

    # ----------------------------------------------------
    # Dispatcher
    # ----------------------------------------------------

    def handle(
        self,
        command: dict,
    ) -> None:

        try:

            command_type = command.get("type")

            match command_type:

                case "mouse_move":

                    self.move(
                        command["x"],
                        command["y"],
                    )

                case "mouse_down":

                    self.mouse_down()

                case "mouse_up":

                    self.mouse_up()

                case "left_click":

                    self.left_click()

                case "right_click":

                    self.right_click()

                case "double_click":

                    self.double_click()

                case "scroll":

                    self.scroll(
                        command.get("deltaY", 0),
                    )

                case _:

                    logger.warning(
                        "Unknown command: %s",
                        command_type,
                    )

        except Exception:

            logger.exception(
                "Failed to execute input command."
            )

    # ----------------------------------------------------
    # Movement
    # ----------------------------------------------------

    def move(
        self,
        normalized_x: float,
        normalized_y: float,
    ) -> None:

        width, height = pyautogui.size()

        x = int(normalized_x * width)
        y = int(normalized_y * height)

        x = max(
            0,
            min(x, width - 1),
        )

        y = max(
            0,
            min(y, height - 1),
        )

        pyautogui.moveTo(
            x,
            y,
            duration=0,
        )

    # ----------------------------------------------------
    # Low-level Mouse
    # ----------------------------------------------------

    def mouse_down(self) -> None:

        logger.info("Mouse Down")

        pyautogui.mouseDown()

    def mouse_up(self) -> None:

        logger.info("Mouse Up")

        pyautogui.mouseUp()

    def scroll(
        self,
        delta_y: float,
    ) -> None:

        logger.info(
            "Scroll %.2f",
            delta_y,
        )

        pyautogui.scroll(
            int(-delta_y),
        )

    # ----------------------------------------------------
    # High-level Mouse
    # ----------------------------------------------------

    def left_click(self) -> None:

        logger.info("Left Click")

        pyautogui.click()

    def right_click(self) -> None:

        logger.info("Right Click")

        pyautogui.rightClick()

    def double_click(self) -> None:

        logger.info("Double Click")

        pyautogui.doubleClick()


input_controller = InputController()