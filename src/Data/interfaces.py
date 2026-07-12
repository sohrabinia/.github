"""
Data Intelligence Layer Foundation.
Defines market data models, repository abstractions, data normalizers, validators,
and placeholder data provider adapter blueprints.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Callable, List
from src.Core.domain import Asset


@dataclass(frozen=True)
class MarketDataPoint:
    asset_id: str
    timestamp: datetime
    open_price: float
    high_price: float
    low_price: float
    close_price: float
    volume: float


@dataclass(frozen=True)
class MarketDataRequest:
    asset: Asset
    start_time: datetime
    end_time: datetime
    timeframe: str


@dataclass(frozen=True)
class MarketDataResponse:
    request: MarketDataRequest
    data_points: List[MarketDataPoint] = field(default_factory=list)
    retrieved_at: datetime = field(default_factory=datetime.utcnow)


@dataclass(frozen=True)
class MarketDataSourceInfo:
    provider_name: str
    version: str
    data_type: str


@dataclass(frozen=True)
class DataQualityReport:
    total_records: int
    valid_records: int
    invalid_records: int
    warnings: List[str] = field(default_factory=list)


class IMarketDataProvider(ABC):
    """Retrieves market data from external feeds."""

    @abstractmethod
    def get_market_data(self, request: MarketDataRequest) -> MarketDataResponse:
        pass


class IHistoricalDataRepository(ABC):
    """Stores and retrieves historical market data."""

    @abstractmethod
    def save_data(self, data_points: List[MarketDataPoint]) -> bool:
        pass

    @abstractmethod
    def get_historical_data(self, request: MarketDataRequest) -> MarketDataResponse:
        pass


class IMarketDataNormalizer(ABC):
    """Converts external formats into RG_V3 internal format."""

    @abstractmethod
    def normalize(self, raw_data: Any) -> MarketDataPoint:
        pass


class IMarketDataValidator(ABC):
    """Validates data quality."""

    @abstractmethod
    def validate(self, data_point: MarketDataPoint) -> bool:
        pass


class IDataStreamProvider(ABC):
    """Provides future real-time streaming abstraction."""

    @abstractmethod
    def subscribe_stream(self, symbol: str, callback: Callable[[MarketDataPoint], None]) -> None:
        pass


class IDataQualityChecker(ABC):
    """Validates lists of records and returns quality reports."""

    @abstractmethod
    def check_quality(self, data_points: List[MarketDataPoint]) -> DataQualityReport:
        pass


# Placeholder Providers
class MetaTrader5Provider(IMarketDataProvider):
    """MetaTrader5 placeholder provider."""

    def get_market_data(self, request: MarketDataRequest) -> MarketDataResponse:
        return MarketDataResponse(request=request)


class ExchangeProvider(IMarketDataProvider):
    """Exchange API placeholder provider."""

    def get_market_data(self, request: MarketDataRequest) -> MarketDataResponse:
        return MarketDataResponse(request=request)


class FileImportProvider(IMarketDataProvider):
    """File import placeholder provider."""

    def get_market_data(self, request: MarketDataRequest) -> MarketDataResponse:
        return MarketDataResponse(request=request)
