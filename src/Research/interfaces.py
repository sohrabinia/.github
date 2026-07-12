"""
Research Intelligence Layer Foundation.
Handles market observations, research requests, and returns research results and insights.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List
from src.Core.domain import Asset, MarketCondition
from src.Core.value_objects import ConfidenceLevel


@dataclass(frozen=True)
class MarketObservation:
    observation_id: str
    timestamp: datetime
    data: Dict[str, Any]


@dataclass(frozen=True)
class ResearchRequest:
    request_id: str
    asset: Asset
    parameters: Dict[str, Any]


@dataclass(frozen=True)
class MarketInsight:
    insight_id: str
    timestamp: datetime
    indicator_name: str
    value: float
    confidence: ConfidenceLevel


@dataclass(frozen=True)
class ResearchResult:
    result_id: str
    request: ResearchRequest
    market_condition: MarketCondition
    insights: List[MarketInsight] = field(default_factory=list)
    confidence_score: ConfidenceLevel = field(default_factory=lambda: ConfidenceLevel(1.0))
    created_at: datetime = field(default_factory=datetime.utcnow)


class IResearchEngine(ABC):
    """Retrieves and coordinates research requests."""

    @abstractmethod
    def run_research(self, request: ResearchRequest) -> ResearchResult:
        pass


class IMarketAnalyzer(ABC):
    """Analyzes market state and condition types."""

    @abstractmethod
    def evaluate_condition(self, observations: List[MarketObservation]) -> MarketCondition:
        pass
