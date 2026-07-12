"""
Learning & Evolution Layer.
Tracks execution slippage and model performance metrics, and proposes suggestions
to fine-tune active strategies.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional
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


class ILearningProcessor(ABC):
    """Processes historical execution feedback to assign model reward multipliers."""

    @abstractmethod
    def ingest_feedback(self, feedback: CoreLearningFeedback) -> PerformanceRecord:
        pass


class IOptimizationEngine(ABC):
    """Generates parameterized recommendations to evolve platform models over time."""

    @abstractmethod
    def generate_tuning_suggestions(self, history: List[PerformanceRecord]) -> List[ImprovementSuggestion]:
        pass


# Functional Framework Implementations
class LearningProcessor(ILearningProcessor):
    """Analyzes realized feedback vectors to produce performance statistics."""

    def ingest_feedback(self, feedback: CoreLearningFeedback) -> PerformanceRecord:
        # Ingest outcome text and extract mock metrics for learning
        outcome_parts = feedback.outcome.split("|")
        slippage = 12.5  # default
        pnl = 50.0  # default

        for part in outcome_parts:
            if "slippage:" in part:
                try:
                    slippage = float(part.split(":")[1])
                except ValueError:
                    pass
            if "pnl:" in part:
                try:
                    pnl = float(part.split(":")[1])
                except ValueError:
                    pass

        return PerformanceRecord(
            record_id=f"rec-{feedback.id}",
            asset_id=feedback.source,
            total_rebalances=1,
            slippage_avg_bps=slippage,
            pnl_realized=pnl
        )


class PerformanceAnalyzer:
    """Analyzes a series of performance records to track operational metrics."""

    def calculate_cumulative_pnl(self, records: List[PerformanceRecord]) -> float:
        return sum(rec.pnl_realized for rec in records)

    def calculate_average_slippage(self, records: List[PerformanceRecord]) -> float:
        if not records:
            return 0.0
        return sum(rec.slippage_avg_bps for rec in records) / len(records)


class OptimizationEngine(IOptimizationEngine):
    """Generates parameterized suggestions to tune lookbacks and allocation bounds."""

    def generate_tuning_suggestions(self, history: List[PerformanceRecord]) -> List[ImprovementSuggestion]:
        suggestions = []
        if not history:
            return suggestions

        # Analyze average slippage to generate improvement suggestions
        avg_slip = sum(rec.slippage_avg_bps for rec in history) / len(history)
        if avg_slip > 15.0:
            suggestions.append(
                ImprovementSuggestion(
                    suggestion_id="sug-slip-opt",
                    timestamp=datetime.utcnow(),
                    component_name="ExecutionRouter",
                    parameter_delta={"max_slippage_bps": -2.5},
                    rationale=f"Average slippage of {avg_slip:.1f} bps exceeds limit. Recommend tightening slippage boundary."
                )
            )

        return suggestions


class ImprovementTracker:
    """Tracks active and applied improvement parameters."""

    def __init__(self) -> None:
        self._suggestions: List[ImprovementSuggestion] = []
        self._applied_suggestions: List[str] = []

    def track_suggestion(self, suggestion: ImprovementSuggestion) -> None:
        self._suggestions.append(suggestion)

    def apply_suggestion(self, suggestion_id: str) -> bool:
        for sug in self._suggestions:
            if sug.suggestion_id == suggestion_id:
                if suggestion_id not in self._applied_suggestions:
                    self._applied_suggestions.append(suggestion_id)
                    return True
        return False
