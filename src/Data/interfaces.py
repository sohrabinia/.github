"""
Interfaces and client specifications for the Data Layer (Acquisition & Storage).
Extends core market data interfaces for concrete platform data pipelines.
"""

from abc import ABC, abstractmethod
from typing import List, Optional, Set
from src.Core.domain import Instrument, Tick, Bar
from src.Core.interfaces import IMarketDataFetcher, IMarketDataStreamer, IMarketDataStorage


class IInstrumentRegistry(ABC):
    """
    Interface for discovering, caching, and querying tradeable instruments.
    """

    @abstractmethod
    def register_instrument(self, instrument: Instrument) -> None:
        """Add an instrument to the platform registry."""
        pass

    @abstractmethod
    def get_instrument(self, symbol: str) -> Optional[Instrument]:
        """Look up an instrument by its unique symbol."""
        pass

    @abstractmethod
    def get_all_instruments(self) -> List[Instrument]:
        """Retrieve all currently registered tradeable assets."""
        pass


class IMarketDataPipeline(ABC):
    """
    Orchestrates the flow of market data from ingestion, streaming, to database replication.
    """

    @abstractmethod
    def initialize(self) -> None:
        """Initialize pipeline connections and check storage connectivity."""
        pass

    @abstractmethod
    def start_realtime_stream(self, symbols: List[str]) -> None:
        """Connect streams and route incoming ticks/bars to subscribers and storage."""
        pass

    @abstractmethod
    def stop_realtime_stream(self) -> None:
        """Safely disconnect streams and flush memory buffers to database."""
        pass
