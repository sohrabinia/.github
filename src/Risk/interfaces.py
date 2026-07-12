"""
Risk Intelligence Layer.
Defines risk profiles, portfolio exposure tracking, and risk assessment outputs.
Includes dynamic exposure, risk scoring, and drawdown analysis frameworks.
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


# Interfaces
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


# Functional Implementations
class BaseRiskAnalyzer(RiskAnalyzer):
    """Implements baseline risk profile generation."""

    def analyze_asset_risk(self, asset: Asset) -> RiskProfile:
        # Default risk profiling limits
        return RiskProfile(
            asset_id=asset.id,
            max_drawdown_limit=15.0,  # 15% drawdown cap
            volatility_limit=2.5  # 2.5% max hourly standard deviation
        )


class BaseRiskEvaluator(RiskEvaluator):
    """Implements dynamic dynamic risk exposure checks."""

    def evaluate_risk(self, asset: Asset, profile: RiskProfile, portfolio: PortfolioRisk) -> CoreRiskAssessment:
        # Compute dynamic risk score out of 100.0 based on portfolio drawdown and limits
        leverage_penalty = sum(exp.leverage_multiple for exp in portfolio.exposures if exp.asset_id == asset.id) * 10.0
        drawdown_ratio = (portfolio.overall_drawdown / profile.max_drawdown_limit) * 50.0

        raw_score = min(max(leverage_penalty + drawdown_ratio, 0.0), 100.0)
        risk_score = Score(raw_score)

        # Classify risk level
        if raw_score > 75.0:
            level = "Critical"
        elif raw_score > 50.0:
            level = "High"
        elif raw_score > 25.0:
            level = "Medium"
        else:
            level = "Low"

        return CoreRiskAssessment(
            _id=f"risk-assess-{asset.id}",
            asset=asset,
            risk_score=risk_score,
            risk_level=level,
            created_at=datetime.utcnow()
        )


class PortfolioRiskEngine:
    """Core engine responsible for portfolio exposure and drawdown analysis."""

    def analyze_portfolio_exposures(self, assets: List[Asset], current_values: List[float], leverages: List[float]) -> PortfolioRisk:
        exposures = []
        total_val = sum(current_values)
        if total_val == 0.0:
            total_val = 1.0

        for asset, val, lev in zip(assets, current_values, leverages):
            exposures.append(
                ExposureModel(
                    asset_id=asset.id,
                    current_exposure=(val / total_val) * 100.0,
                    leverage_multiple=lev
                )
            )

        # Baseline portfolio-level aggregate score and mock overall drawdown (e.g. 3.5%)
        agg_score_val = min(len(assets) * 12.5, 100.0)
        return PortfolioRisk(
            aggregate_risk_score=Score(agg_score_val),
            overall_drawdown=3.5,
            exposures=exposures
        )
