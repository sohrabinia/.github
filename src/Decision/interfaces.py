"""
Interfaces and abstractions for the Decision Intelligence Layer.
Provides consensus arbitration, rebalancing decisions, and state validation.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from src.Core.domain import RiskAssessment, PortfolioDecision, Position, DecisionDirective


class IDecisionStateMachine(ABC):
    """
    Tracks and validates the platform's state transitions, ensuring that
    decisions transition cleanly and prevent split-brain/out-of-sync executions.
    """

    @property
    @abstractmethod
    def current_state(self) -> str:
        """Get the identifier of the current decision machine state."""
        pass

    @abstractmethod
    def transition_to(self, target_state: str) -> None:
        """Transition state machine, validating that the sequence is permissible."""
        pass

    @abstractmethod
    def generate_signature(self) -> str:
        """Create a cryptographic or string hash representation of the current system state."""
        pass


class IEmergencyCircuitBreaker(ABC):
    """
    Sub-system that intercepts execution requests and forces emergency halts,
    immediate liquidations, or defensive modes in extreme systemic conditions.
    """

    @property
    @abstractmethod
    def is_tripped(self) -> bool:
        """Check if the circuit breaker is currently active and blocking trades."""
        pass

    @abstractmethod
    def trip_breaker(self, reason: str) -> None:
        """Trigger emergency stop/defensive mode manually or via programmatic rule."""
        pass

    @abstractmethod
    def reset_breaker(self) -> None:
        """Manually clear circuit conditions and return system to normal operations."""
        pass


class IConsensusArbiter(ABC):
    """
    Coordinates multi-strategy proposals and risk assessments. Formulates precise
    rebalance/liquidation directives.
    """

    @abstractmethod
    def formulate_directives(
        self,
        assessment: RiskAssessment,
        current_positions: List[Position]
    ) -> List[DecisionDirective]:
        """Align risk-adjusted weights with current positions to generate direct execution tasks."""
        pass
