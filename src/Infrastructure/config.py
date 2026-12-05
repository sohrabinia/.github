"""
Platform Configuration management.
Parses environment flags and defines dynamic endpoints and safety caps.
"""

import os
from typing import Dict, Any


class AppConfig:
    """
    Centralized configuration wrapper for the RG_V3 Platform.
    """

    def __init__(self, env: str = "DEVELOPMENT") -> None:
        self.env = env.upper()
        self.debug = True
        self.api_key = os.getenv("RG_API_KEY", "platform-mock-key")
        self.max_leverage = 1.0

    def dump_config(self) -> Dict[str, Any]:
        """Export serialized configuration parameters."""
        return {
            "env": self.env,
            "debug": self.debug,
            "max_leverage": self.max_leverage,
        }
