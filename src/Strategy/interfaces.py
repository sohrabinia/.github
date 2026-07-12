"""
Strategy Intelligence Layer.
Defines strategy configuration structures, evaluates candidate concepts against research metrics,
and compares active strategy definitions.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional
from src.Core.domain import Asset, ResearchReport, StrategyCandidate
from src.Core.value_objects import Score


@dataclass(frozen=True)
class StrategyDefinition:
    strategy_id: str
    name: str
    parameters: Dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class StrategyScore:
    score_id: str
    alpha_score: Score
    sharpe_score: Score
    drawdown_score: Score


@dataclass(frozen=True)
class StrategyEvaluation:
    evaluation_id: str
    strategy_id: str
    report_id: str
    score: StrategyScore
    is_qualified: bool
    evaluated_at: datetime = field(default_factory=datetime.utcnow)


# Service Interfaces
class StrategyRegistry:
    """Registry managing active strategy definitions and concepts."""

    def __init__(self) -> None:
        self._strategies: Dict[str, StrategyDefinition] = {}

    def register_strategy(self, definition: StrategyDefinition) -> None:
        self._strategies[definition.strategy_id] = definition

    def get_strategy(self, strategy_id: str) -> Optional[StrategyDefinition]:
        return self._strategies.get(strategy_id)

    def get_all_strategies(self) -> List[StrategyDefinition]:
        return list(self._strategies.values())


class StrategyEvaluator(ABC):
    """Evaluates strategy candidates against current research metrics."""

    @abstractmethod
    def evaluate_strategy(self, definition: StrategyDefinition, report: ResearchReport) -> StrategyEvaluation:
        pass


# Functional Framework Implementations
class BaseStrategyEvaluator(StrategyEvaluator):
    """Implements generic evaluation of candidate concepts without hardcoded BUY/SELL triggers."""

    def evaluate_strategy(self, definition: StrategyDefinition, report: ResearchReport) -> StrategyEvaluation:
        # Evaluate conceptual suitability based on market condition
        is_trend_strategy = "trend" in definition.name.lower()
        is_trending_market = report.market_condition.value == "Trending"

        # Determine alignment qualification score
        alignment_score = 90.0 if (is_trend_strategy == is_trending_market) else 50.0

        # Create StrategyScore
        score = StrategyScore(
            score_id=f"score-{definition.strategy_id}",
            alpha_score=Score(alignment_score),
            sharpe_score=Score(report.confidence_score.value * 100.0),
            drawdown_score=Score(75.0)
        )

        return StrategyEvaluation(
            evaluation_id=f"eval-{definition.strategy_id}",
            strategy_id=definition.strategy_id,
            report_id=report.id,
            score=score,
            is_qualified=(alignment_score >= 60.0)
        )


class StrategyComparisonEngine:
    """Compares different strategy evaluation outputs to rank candidates."""

    def compare_candidates(self, evaluations: List[StrategyEvaluation]) -> List[StrategyEvaluation]:
        """Rank strategies descending by aggregate alpha and sharpe score."""
        return sorted(
            evaluations,
            key=lambda ev: (ev.score.alpha_score.value + ev.score.sharpe_score.value),
            reverse=True
        )
