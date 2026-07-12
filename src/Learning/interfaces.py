"""
Learning & Evolution Layer Foundation.
Defines model feedback telemetry, performance metrics, and optimization engine contracts.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List
from src.Core.domain import LearningFeedback as CoreLearningFeedback


@dataclass(frozen=True)
class PerformanceRecord:
    record_id: str
    asset_id: str
    total_rebalances: int
    slippage_avg_bps: float
    pnl_realized: float


@dataclass(frozen=True)
class ImprovementSuggestion:
    suggestion_id: str
    timestamp: datetime
    component_name: str
    parameter_delta: Dict[str, float]
    rationale: str


class LearningProcessor(ABC):
    """Processes historical execution feedback to assign model reward multipliers."""

    @abstractmethod
    def ingest_feedback(self, feedback: CoreLearningFeedback) -> PerformanceRecord:
        pass


class OptimizationEngine(ABC):
    """Generates parameterized recommendations to evolve platform models over time."""

    @abstractmethod
    def generate_tuning_suggestions(self, history: List[PerformanceRecord]) -> List[ImprovementSuggestion]:
        pass
