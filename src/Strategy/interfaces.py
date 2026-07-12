"""
Interfaces and abstractions for the Strategy Intelligence Layer.
Guides strategy signal formulation and regime-aware dynamic allocation.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any
from src.Core.domain import MarketRegime, ResearchReport, StrategyInsight, StrategySignal
from src.Core.interfaces import IStrategyGenerator


class IRegimeClassifier(ABC):
    """
    Classifies the current state of a financial asset or macro market into standard MarketRegimes.
    """

    @abstractmethod
    def classify_regime(self, context: Dict[str, Any]) -> MarketRegime:
        """Evaluate technical indicators, volatility, and order book dynamics to identify current regime."""
        pass


class IPortfolioOptimizer(ABC):
    """
    Solves optimization algorithms (e.g., Mean-Variance, Black-Litterman, Risk Parity)
    to transform StrategySignals and risk expectations into optimal target portfolio weights.
    """

    @abstractmethod
    def optimize_weights(
        self, signals: List[StrategySignal], constraints: Dict[str, Any]
    ) -> Dict[str, float]:
        """Perform quantitative optimization to obtain target allocations (Symbol -> Weight)."""
        pass


class IMultiTimeframeStrategy(IStrategyGenerator, ABC):
    """
    A unified framework for strategies generating signals across multiple correlated horizons
    (e.g., combining high-frequency alpha with low-frequency momentum).
    """

    @abstractmethod
    def get_supported_timeframes(self) -> List[str]:
        """Return the list of timeframes (e.g. ['5m', '1h', '1d']) monitored by this strategy."""
        pass
