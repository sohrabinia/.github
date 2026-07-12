"""
Strategy Intelligence Layer Foundation.
Defines strategy configuration structures, evaluation summaries, and scoring indices,
as well as registry and evaluation pipeline concepts.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List
from src.Core.domain import Asset, ResearchReport
from src.Core.value_objects import Score


@dataclass(frozen=True)
class StrategyDefinition:
    strategy_id: str
    name: str
    parameters: Dict[str, str]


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


class StrategyRegistry:
    """Registry managing active strategy definitions."""

    def __init__(self) -> None:
        self._strategies: Dict[str, StrategyDefinition] = {}

    def register_strategy(self, definition: StrategyDefinition) -> None:
        self._strategies[definition.strategy_id] = definition

    def get_strategy(self, strategy_id: str) -> StrategyDefinition:
        return self._strategies.get(strategy_id)  # type: ignore


class StrategyEvaluator(ABC):
    """Evaluates strategy candidates against current research metrics."""

    @abstractmethod
    def evaluate_strategy(self, definition: StrategyDefinition, report: ResearchReport) -> StrategyEvaluation:
        pass
