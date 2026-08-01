from __future__ import annotations

from dataclasses import dataclass

from shared.protocol.base import ProtocolMessage


@dataclass(slots=True)
class MouseMoveMessage(ProtocolMessage):
    """
    Move the remote cursor using normalized coordinates.
    """

    type: str = "mouse_move"

    x: float = 0.0

    y: float = 0.0