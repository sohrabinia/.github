"""
Trading Execution Layer Foundation.
Defines execution provider abstract contracts, order manager wrappers, and broker adapter specifications.
Includes zero live execution dependencies or broker lock-in.
"""

from abc import ABC, abstractmethod
from src.Core.domain import Asset


class IBrokerAdapter(ABC):
    """Abstraction interface connecting directly to broker networks."""

    @property
    @abstractmethod
    def broker_name(self) -> str:
        pass

    @abstractmethod
    def submit_broker_order(self, order_id: str, asset: Asset, quantity: float) -> bool:
        pass


class IOrderManager(ABC):
    """Manages order states, lifecycles, and audit logs."""

    @abstractmethod
    def create_order(self, asset: Asset, quantity: float) -> str:
        pass

    @abstractmethod
    def track_order(self, order_id: str) -> str:
        pass


class IExecutionProvider(ABC):
    """Translates pipeline decisions into active trade executions."""

    @abstractmethod
    def execute_directive(self, asset: Asset, action: str, quantity: float) -> bool:
        pass


# Placeholder Adapters
class MT5Adapter(IBrokerAdapter):
    """MetaTrader5 placeholder adapter."""

    @property
    def broker_name(self) -> str:
        return "MetaTrader5_Mock_Broker"

    def submit_broker_order(self, order_id: str, asset: Asset, quantity: float) -> bool:
        return True


class GenericBrokerAdapter(IBrokerAdapter):
    """Generic placeholder broker adapter."""

    @property
    def broker_name(self) -> str:
        return "Generic_Mock_Broker"

    def submit_broker_order(self, order_id: str, asset: Asset, quantity: float) -> bool:
        return True
