"""
Interfaces and abstractions for the Learning & Evolution Layer.
Supports reinforcement learning (RL) feedback loops, feature store, and model hyperparameter auto-tuning.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from src.Core.domain import LearningFeedback, PerformanceMetrics


class IPerformanceMetricsCalculator(ABC):
    """
    Computes standard risk-adjusted and performance statistics (Sharpe, Sortino, max drawdown, win rate)
    used as the reward signal for reinforcement learning and feedback optimization.
    """

    @abstractmethod
    def calculate_metrics(self, history: List[LearningFeedback]) -> Dict[str, float]:
        """Produce standard portfolio efficiency coefficients and trading health metrics."""
        pass


class IFeatureStore(ABC):
    """
    Unified feature store interface. Ensures consistency between historical research
    backtesting and real-time inference feature calculation.
    """

    @abstractmethod
    def write_features(self, symbol: str, features: Dict[str, Any]) -> None:
        """Cache feature vectors for model retraining or real-time lookup."""
        pass

    @abstractmethod
    def read_latest_features(self, symbol: str) -> Dict[str, Any]:
        """Fetch the most recent compute state for model ingestion."""
        pass


class IHyperparameterTuner(ABC):
    """
    Applies search algorithms (e.g., Bayesian Optimization, Genetic Algorithms)
    to optimize system parameters like risk limits, strategy weights, and feature horizons.
    """

    @abstractmethod
    def trigger_auto_tuning(self) -> Dict[str, Any]:
        """Run tuning passes over historical backtest runs and feedback telemetry to update hyperparameters."""
        pass
