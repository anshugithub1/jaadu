from __future__ import annotations

from pydantic import BaseModel, Field


class AppConfig(BaseModel):
    """
    Application configuration loaded from config/config.json.
    """

    device_name: str = Field(min_length=1)
    server_url: str = Field(min_length=1)

    auto_start: bool = True
    auto_reconnect: bool = True

    jpeg_quality: int = Field(ge=10, le=100)
    maximum_width: int = Field(gt=100)

    fps_idle: int = Field(gt=0)
    fps_active: int = Field(gt=0)

    debug: bool = False


class PairedDevice(BaseModel):
    """
    Represents one trusted paired device.
    """

    device_id: str
    pairing_key: str
    paired_at: str


class ScreenSize(BaseModel):
    width: int
    height: int


class NormalizedCoordinate(BaseModel):
    """
    Browser coordinates normalized between 0.0 and 1.0.
    """

    x: float = Field(ge=0.0, le=1.0)
    y: float = Field(ge=0.0, le=1.0)