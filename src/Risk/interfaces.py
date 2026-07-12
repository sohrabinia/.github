"""
Risk Intelligence Layer Foundation.
Defines risk profiles, portfolio exposure tracking, and risk assessment outputs.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import List
from src.Core.domain import Asset, RiskAssessment as CoreRiskAssessment
from src.Core.value_objects import Score


@dataclass(frozen=True)
class RiskProfile:
    asset_id: str
    max_drawdown_limit: float
    volatility_limit: float


@dataclass(frozen=True)
class ExposureModel:
    asset_id: str
    current_exposure: float
    leverage_multiple: float


@dataclass(frozen=True)
class PortfolioRisk:
    aggregate_risk_score: Score
    overall_drawdown: float
    exposures: List[ExposureModel] = field(default_factory=list)


class RiskAnalyzer(ABC):
    """Analyzes historical volatility and metrics to output static RiskProfiles."""

    @abstractmethod
    def analyze_asset_risk(self, asset: Asset) -> RiskProfile:
        pass


class RiskEvaluator(ABC):
    """Evaluates dynamic exposures against active limits to yield RiskAssessments."""

    @abstractmethod
    def evaluate_risk(self, asset: Asset, profile: RiskProfile, portfolio: PortfolioRisk) -> CoreRiskAssessment:
        pass
