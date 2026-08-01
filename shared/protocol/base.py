from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(slots=True)
class ProtocolMessage:
    """
    Base class for all WebSocket protocol messages.
    """

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)