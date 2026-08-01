from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field

from shared.constants import PROTOCOL_VERSION


class MessageType(str, Enum):
    HELLO = "hello"

    FRAME = "frame"
    CURSOR = "cursor"

    MOUSE_MOVE = "mouse_move"
    MOUSE_DOWN = "mouse_down"
    MOUSE_UP = "mouse_up"
    CLICK = "click"
    DOUBLE_CLICK = "double_click"
    SCROLL = "scroll"

    PAIR = "pair"

    HEARTBEAT = "heartbeat"

    ERROR = "error"


class BaseMessage(BaseModel):
    version: int = PROTOCOL_VERSION
    type: MessageType


class MouseMoveMessage(BaseMessage):
    type: MessageType = MessageType.MOUSE_MOVE

    x: float = Field(ge=0.0, le=1.0)
    y: float = Field(ge=0.0, le=1.0)


class MouseButtonMessage(BaseMessage):
    type: MessageType

    button: str


class ScrollMessage(BaseMessage):
    type: MessageType = MessageType.SCROLL

    delta: int


class HeartbeatMessage(BaseMessage):
    type: MessageType = MessageType.HEARTBEAT


class ErrorMessage(BaseMessage):
    type: MessageType = MessageType.ERROR

    message: str