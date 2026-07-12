"""
Configuration management for the RG_V3 Autonomous Financial Intelligence Platform.
Supports environment-variable based configuration and dynamic environment selection.
"""

import os
from typing import Dict, Any, Optional


class AppConfig:
    """
    Centralized configurations wrapper. Parses environment flags and defines platform limits.
    """

    def __init__(self, env: Optional[str] = None):
        self.env = env or os.getenv("RG_ENV", "DEVELOPMENT").upper()
        self.debug = os.getenv("RG_DEBUG", "True").lower() in ("true", "1", "yes")

        # Ingress / Market Data Configs
        self.data_feed_url = os.getenv("RG_DATA_FEED_URL", "wss://feed.rg-platform.net/v3")
        self.db_connection_str = os.getenv("RG_DB_CONN", "sqlite:///:memory:")

        # Risk thresholds
        self.max_portfolio_leverage = float(os.getenv("RG_MAX_LEVERAGE", "1.5"))
        self.max_drawdown_limit_bps = int(os.getenv("RG_MAX_DRAWDOWN_BPS", "500"))  # 5% max drawdown
        self.default_slippage_limit_bps = float(os.getenv("RG_DEFAULT_SLIPPAGE_BPS", "15.0"))

        # Execution limits
        self.execution_dry_run = os.getenv("RG_EXECUTION_DRY_RUN", "True").lower() in ("true", "1")
        self.venues: Dict[str, str] = {
            "PRIMARY_CEX": os.getenv("RG_PRIMARY_CEX_API_KEY", "mock-cex-key"),
            "DEX_AGGREGATOR": os.getenv("RG_DEX_API_KEY", "mock-dex-key"),
        }

    def get_venue_credentials(self, venue_id: str) -> Optional[str]:
        """Fetch API credentials for registered routing venues."""
        return self.venues.get(venue_id)

    def dump_config(self) -> Dict[str, Any]:
        """Export serialized configuration map for telemetry logging, hiding sensitive credentials."""
        return {
            "env": self.env,
            "debug": self.debug,
            "data_feed_url": self.data_feed_url,
            "max_portfolio_leverage": self.max_portfolio_leverage,
            "max_drawdown_limit_bps": self.max_drawdown_limit_bps,
            "default_slippage_limit_bps": self.default_slippage_limit_bps,
            "execution_dry_run": self.execution_dry_run,
            "registered_venues": list(self.venues.keys()),
        }
