"""
Domain Value Objects for the RG_V3 Platform.
Immutable, self-validating data structures with structural equality and hash capabilities.
"""

from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class InvalidValueObjectException(Exception):
    """Exception thrown when a value object fails its structural validation constraints."""
    pass


class MarketCondition(Enum):
    Trending = "Trending"
    Ranging = "Ranging"
    Volatile = "Volatile"
    Unknown = "Unknown"


@dataclass(frozen=True)
class AssetSymbol:
    value: str

    def __post_init__(self) -> None:
        if not self.value or not isinstance(self.value, str):
            raise InvalidValueObjectException("AssetSymbol must be a non-empty string.")
        if len(self.value.strip()) == 0:
            raise InvalidValueObjectException("AssetSymbol cannot be purely whitespace.")


@dataclass(frozen=True)
class CurrencyCode:
    value: str

    def __post_init__(self) -> None:
        if not self.value or not isinstance(self.value, str):
            raise InvalidValueObjectException("CurrencyCode must be a non-empty string.")
        clean_val = self.value.strip()
        if len(clean_val) < 3 or len(clean_val) > 4:
            raise InvalidValueObjectException("CurrencyCode must be exactly 3 or 4 characters.")


@dataclass(frozen=True)
class Score:
    value: float

    def __post_init__(self) -> None:
        try:
            val = float(self.value)
        except (TypeError, ValueError):
            raise InvalidValueObjectException("Score must be a numerical representation.")
        if val < 0.0 or val > 100.0:
            raise InvalidValueObjectException("Score must reside strictly within [0.0, 100.0].")


@dataclass(frozen=True)
class ConfidenceLevel:
    value: float

    def __post_init__(self) -> None:
        try:
            val = float(self.value)
        except (TypeError, ValueError):
            raise InvalidValueObjectException("ConfidenceLevel must be a numerical representation.")
        if val < 0.0 or val > 1.0:
            raise InvalidValueObjectException("ConfidenceLevel must reside strictly within [0.0, 1.0].")


@dataclass(frozen=True)
class PriceSnapshot:
    asset_id: str
    timestamp: datetime
    open_price: float
    high_price: float
    low_price: float
    close_price: float
    volume: float

    def __post_init__(self) -> None:
        if not self.asset_id:
            raise InvalidValueObjectException("PriceSnapshot requires an asset identity.")
        if self.open_price < 0.0 or self.high_price < 0.0 or self.low_price < 0.0 or self.close_price < 0.0 or self.volume < 0.0:
            raise InvalidValueObjectException("Price parameters cannot be negative values.")
        if self.low_price > self.high_price:
            raise InvalidValueObjectException("Low price cannot exceed High price.")
