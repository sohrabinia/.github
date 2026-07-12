"""
Interfaces and abstractions for the Risk Intelligence Layer.
Enforces structural capital safety, drawdown ceilings, and exposure policies.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Tuple
from src.Core.domain import RiskAssessment, StrategyInsight, RiskConstraint, Position


class IRiskPolicy(ABC):
    """
    A specific safety limit or constraint rule that must be evaluated
    before any trading action is dispatched.
    """

    @property
    @abstractmethod
    def policy_name(self) -> str:
        """Name of the risk constraint policy."""
        pass

    @abstractmethod
    def evaluate(
        self, target_weights: Dict[str, float], current_positions: List[Position]
    ) -> RiskConstraint:
        """Analyze proposed target allocations and return validation/violation metrics."""
        pass


class IVolatilityModel(ABC):
    """
    Calculates historical, implied, or predicted volatility and risk metrics (e.g. VaR, Expected Shortfall).
    """

    @abstractmethod
    def calculate_var(
        self, positions: List[Position], confidence_level: float = 0.99
    ) -> float:
        """Calculate Value at Risk (VaR) for the current portfolio distribution."""
        pass

    @abstractmethod
    def calculate_expected_shortfall(
        self, positions: List[Position], confidence_level: float = 0.99
    ) -> float:
        """Calculate the average loss in worst-case scenarios beyond the VaR threshold."""
        pass


class IPowerArbiter(ABC):
    """
    Primary engine that combines multiple risk policies, performs dynamic sizing down,
    and yields the comprehensive RiskAssessment block.
    """

    @abstractmethod
    def register_policy(self, policy: IRiskPolicy) -> None:
        """Register an active risk limit constraint to the arbiter."""
        pass

    @abstractmethod
    def evaluate_allocations(
        self, strategy_insight: StrategyInsight, current_positions: List[Position]
    ) -> RiskAssessment:
        """Review strategy target weight allocations under active policies to yield approved/scaled configurations."""
        pass
