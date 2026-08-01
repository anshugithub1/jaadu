from __future__ import annotations

import json
from functools import lru_cache

from shared.constants import CONFIG_FILE
from shared.models import AppConfig


@lru_cache(maxsize=1)
def load_config() -> AppConfig:
    """
    Load and validate the application configuration.

    The configuration is loaded only once during the application's lifetime.
    Any validation errors will stop the application immediately.
    """

    with CONFIG_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    return AppConfig.model_validate(data)