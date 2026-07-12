"""
Core domain Entities and Enums for the RG_V3 Platform.
"""

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Any, Dict
from src.Core.base import IEntity
from src.Core.value_objects import (
    AssetSymbol,
    CurrencyCode,
    Score,
    ConfidenceLevel,
    PriceSnapshot,
    MarketCondition,
)


class DecisionResult(Enum):
    Approved = "Approved"
    Rejected = "Rejected"
    ReviewRequired = "ReviewRequired"
    NoAction = "NoAction"


@dataclass(eq=False)
class Asset(IEntity):
    _id: str
    symbol: AssetSymbol
    name: str
    asset_type: str
    market: str
    currency: CurrencyCode

    @property
    def id(self) -> str:
        return self._id


@dataclass(eq=False)
class Market(IEntity):
    _id: str
    name: str
    market_type: str
    trading_hours: str

    @property
    def id(self) -> str:
        return self._id


@dataclass(eq=False)
class ResearchReport(IEntity):
    _id: str
    asset: Asset
    created_at: datetime
    market_condition: MarketCondition
    findings: Dict[str, Any]
    confidence_score: ConfidenceLevel

    @property
    def id(self) -> str:
        return self._id


@dataclass(eq=False)
class StrategyCandidate(IEntity):
    _id: str
    name: str
    description: str
    created_at: datetime
    evaluation_status: str

    @property
    def id(self) -> str:
        return self._id


@dataclass(eq=False)
class RiskAssessment(IEntity):
    _id: str
    asset: Asset
    risk_score: Score
    risk_level: str
    created_at: datetime

    @property
    def id(self) -> str:
        return self._id


@dataclass(eq=False)
class DecisionContext(IEntity):
    _id: str
    market_data: PriceSnapshot
    research_results: ResearchReport
    strategy_evaluation: StrategyCandidate
    risk_assessment: RiskAssessment

    @property
    def id(self) -> str:
        return self._id


@dataclass(eq=False)
class LearningFeedback(IEntity):
    _id: str
    source: str
    created_at: datetime
    outcome: str
    notes: str

    @property
    def id(self) -> str:
        return self._id
