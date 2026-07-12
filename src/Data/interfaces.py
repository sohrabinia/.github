"""
Data Intelligence Layer.
Provides functional market data ingestion, historical loading, data normalization,
data validation, and quality reporting systems.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Callable, Dict, List, Optional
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


# Interfaces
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


# Functional Implementations
class DataNormalizer(IMarketDataNormalizer):
    """Converts external dict raw data into standard MarketDataPoint."""

    def normalize(self, raw_data: Any) -> MarketDataPoint:
        # Expecting raw_data as a dictionary with standard keys
        if not isinstance(raw_data, dict):
            raise ValueError("Raw data must be a dictionary.")
        return MarketDataPoint(
            asset_id=str(raw_data.get("asset_id", "Unknown")),
            timestamp=raw_data.get("timestamp", datetime.utcnow()),
            open_price=float(raw_data.get("open", 0.0)),
            high_price=float(raw_data.get("high", 0.0)),
            low_price=float(raw_data.get("low", 0.0)),
            close_price=float(raw_data.get("close", 0.0)),
            volume=float(raw_data.get("volume", 0.0))
        )


class DataValidator(IMarketDataValidator):
    """Performs validation checks on market data points."""

    def validate(self, data_point: MarketDataPoint) -> bool:
        if not data_point.asset_id:
            return False
        if data_point.open_price <= 0.0 or data_point.high_price <= 0.0 or data_point.low_price <= 0.0 or data_point.close_price <= 0.0:
            return False
        if data_point.low_price > data_point.high_price:
            return False
        return True


class DataQualityChecker(IDataQualityChecker):
    """Evaluates a list of data points and generates quality reports."""

    def check_quality(self, data_points: List[MarketDataPoint]) -> DataQualityReport:
        validator = DataValidator()
        valid_cnt = 0
        invalid_cnt = 0
        warnings = []

        for idx, pt in enumerate(data_points):
            if validator.validate(pt):
                valid_cnt += 1
            else:
                invalid_cnt += 1
                warnings.append(f"Invalid record at index {idx} for asset {pt.asset_id}.")

        return DataQualityReport(
            total_records=len(data_points),
            valid_records=valid_cnt,
            invalid_records=invalid_cnt,
            warnings=warnings
        )


# Functional Providers/Adapters Placeholders
class MetaTrader5DataProvider(IMarketDataProvider):
    """Placeholder adapter for MetaTrader5 extraction."""

    def get_market_data(self, request: MarketDataRequest) -> MarketDataResponse:
        # Simulate MT5 retrieval
        pts = [
            MarketDataPoint(request.asset.id, datetime.utcnow(), 100.0, 105.0, 95.0, 102.0, 1000.0)
        ]
        return MarketDataResponse(request=request, data_points=pts)


class ExchangeDataProvider(IMarketDataProvider):
    """Placeholder adapter for exchange endpoint extraction."""

    def get_market_data(self, request: MarketDataRequest) -> MarketDataResponse:
        # Simulate CEX/DEX API retrieval
        pts = [
            MarketDataPoint(request.asset.id, datetime.utcnow(), 100.0, 105.0, 95.0, 102.0, 1000.0)
        ]
        return MarketDataResponse(request=request, data_points=pts)


class FileDataProvider(IMarketDataProvider):
    """Placeholder adapter for file payload extraction."""

    def get_market_data(self, request: MarketDataRequest) -> MarketDataResponse:
        # Simulate loading from CSV/JSON dumps
        pts = [
            MarketDataPoint(request.asset.id, datetime.utcnow(), 100.0, 105.0, 95.0, 102.0, 1000.0)
        ]
        return MarketDataResponse(request=request, data_points=pts)


# Real Data Services
class MarketDataService:
    """Coordinates market data ingestion, normalization, and quality checks."""

    def __init__(self, provider: IMarketDataProvider, normalizer: IMarketDataNormalizer, validator: IMarketDataValidator) -> None:
        self._provider = provider
        self._normalizer = normalizer
        self._validator = validator

    def ingest_raw_data(self, request: MarketDataRequest, raw_payloads: List[Any]) -> MarketDataResponse:
        """Normalized raw payloads in response to a data request."""
        pts = []
        for payload in raw_payloads:
            try:
                pt = self._normalizer.normalize(payload)
                if self._validator.validate(pt):
                    pts.append(pt)
            except Exception:
                continue
        return MarketDataResponse(request=request, data_points=pts)

    def fetch_live_data(self, request: MarketDataRequest) -> MarketDataResponse:
        """Fetch and return normalized data via the registered provider."""
        return self._provider.get_market_data(request)


class HistoricalDataService:
    """Saves and retrieves historical datasets using repository contracts."""

    def __init__(self, repository: IHistoricalDataRepository) -> None:
        self._repository = repository

    def load_historical_data(self, request: MarketDataRequest) -> MarketDataResponse:
        return self._repository.get_historical_data(request)

    def save_historical_data(self, data_points: List[MarketDataPoint]) -> bool:
        return self._repository.save_data(data_points)
