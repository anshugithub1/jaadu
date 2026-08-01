from __future__ import annotations

from pathlib import Path

# -----------------------------------------------------------------------------
# Project Information
# -----------------------------------------------------------------------------

APP_NAME: str = "Remote Assistant"
APP_VERSION: str = "0.1.0"
PROTOCOL_VERSION: int = 1

# -----------------------------------------------------------------------------
# Directory Paths
# -----------------------------------------------------------------------------

PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent

CONFIG_DIR: Path = PROJECT_ROOT / "config"
LOG_DIR: Path = PROJECT_ROOT / "logs"
WEB_DIR: Path = PROJECT_ROOT / "web"

CONFIG_FILE: Path = CONFIG_DIR / "config.json"
PAIRED_DEVICES_FILE: Path = CONFIG_DIR / "paired_devices.json"

# -----------------------------------------------------------------------------
# Networking
# -----------------------------------------------------------------------------

SERVER_HOST: str = "127.0.0.1"
SERVER_PORT: int = 8000

WS_AGENT_ENDPOINT: str = "/ws/agent"
WS_BROWSER_ENDPOINT: str = "/ws/browser"

# -----------------------------------------------------------------------------
# Streaming Defaults
# -----------------------------------------------------------------------------

DEFAULT_JPEG_QUALITY: int = 55
DEFAULT_MAX_WIDTH: int = 1280

DEFAULT_IDLE_FPS: int = 2
DEFAULT_ACTIVE_FPS: int = 10

# -----------------------------------------------------------------------------
# Reconnection
# -----------------------------------------------------------------------------

INITIAL_RECONNECT_DELAY: float = 1.0
MAX_RECONNECT_DELAY: float = 30.0
RECONNECT_BACKOFF_FACTOR: float = 2.0

# -----------------------------------------------------------------------------
# Logging
# -----------------------------------------------------------------------------

LOG_FILE_NAME: str = "remote_assistant.log"

# -----------------------------------------------------------------------------
# Pairing
# -----------------------------------------------------------------------------

PAIRING_CODE_LENGTH: int = 6
PAIRING_KEY_LENGTH: int = 32