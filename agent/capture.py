from __future__ import annotations

from io import BytesIO

import mss
from PIL import Image

from agent.config_loader import config


class ScreenCapture:
    """
    Captures the primary monitor and returns a JPEG encoded frame.
    """

    def __init__(self) -> None:
        self.jpeg_quality = config.jpeg_quality
        self.maximum_width = config.maximum_width

        self.sct = mss.mss()

    def capture_frame(self) -> tuple[bytes, int, int]:
        """
        Capture the primary monitor.

        Returns:
            (
                jpeg_bytes,
                width,
                height
            )
        """

        monitor = self.sct.monitors[1]

        screenshot = self.sct.grab(monitor)

        image = Image.frombytes(
            "RGB",
            screenshot.size,
            screenshot.rgb,
        )

        image.thumbnail(
            (
                self.maximum_width,
                9999,
            ),
            Image.Resampling.LANCZOS,
        )

        buffer = BytesIO()

        image.save(
            buffer,
            format="JPEG",
            quality=self.jpeg_quality,
            optimize=True,
        )

        return (
            buffer.getvalue(),
            image.width,
            image.height,
        )