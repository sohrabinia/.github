"""
Interfaces and abstractions for the Trading Execution Layer.
Supports venue connection, smart order routing (SOR), and order lifecycle management.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional, Tuple
from src.Core.domain import Order, ExecutionResult, DecisionDirective, PortfolioDecision


class IVenueClient(ABC):
    """
    Adapter interfacing directly with external brokerages, exchanges, or liquidity pools (e.g. Binance, Interactive Brokers, Coinbase).
    """

    @property
    @abstractmethod
    def venue_id(self) -> str:
        """Unique identifier of the execution venue."""
        pass

    @abstractmethod
    def submit_order(self, order: Order) -> ExecutionResult:
        """Post a formatted order to the exchange and return immediate execution parameters."""
        pass

    @abstractmethod
    def cancel_order(self, order_id: str) -> bool:
        """Request cancel execution for an active order on this venue."""
        pass


class ISmartOrderRouter(ABC):
    """
    Determines venue routing based on available order book depth, liquidity fees,
    bid-ask spreads, and latency targets. Splits large child orders across venues.
    """

    @abstractmethod
    def route_directive(
        self, directive: DecisionDirective, active_venues: List[IVenueClient]
    ) -> List[Tuple[IVenueClient, Order]]:
        """Slice execution directives into orders and select optimal venues."""
        pass


class ILatencyTracker(ABC):
    """
    Measures network round-trip latencies, order acceptance, and fill execution slippage to optimize smart routing.
    """

    @abstractmethod
    def record_latency_ms(self, venue_id: str, action: str, latency_ms: float) -> None:
        """Log latency for an API request/websocket receipt."""
        pass

    @abstractmethod
    def get_average_latency(self, venue_id: str) -> float:
        """Query average latency statistics for a given venue."""
        pass
