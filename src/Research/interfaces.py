"""
Research Intelligence Layer.
Processes market observations, analyzes trend and volatility metrics,
and classifies market conditions to yield structured research results.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Optional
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
    parameters: Dict[str, Any] = field(default_factory=dict)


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


# Interfaces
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


# Functional Framework Implementations
class TrendAnalyzer:
    """Evaluates simple trend lines, moving average concepts, and momentum parameters."""

    def analyze_trend(self, observations: List[MarketObservation]) -> float:
        """
        Calculate generic trend strength vector.
        Outputs positive values for bullish, negative values for bearish.
        """
        if not observations:
            return 0.0
        prices = [float(obs.data.get("close", 0.0)) for obs in observations if "close" in obs.data]
        if len(prices) < 2:
            return 0.0
        # Compute baseline slope direction
        return (prices[-1] - prices[0]) / len(prices)


class VolatilityAnalyzer:
    """Evaluates standard deviation and trading ranges over historical observations."""

    def analyze_volatility(self, observations: List[MarketObservation]) -> float:
        """
        Computes generic volatility spread.
        """
        if not observations:
            return 0.0
        prices = [float(obs.data.get("close", 0.0)) for obs in observations if "close" in obs.data]
        if len(prices) < 2:
            return 0.0
        mean = sum(prices) / len(prices)
        variance = sum((p - mean) ** 2 for p in prices) / len(prices)
        return variance ** 0.5


class MarketAnalyzer(IMarketAnalyzer):
    """Classifies dynamic market state regimes using trend and volatility indices."""

    def __init__(self) -> None:
        self._trend_analyzer = TrendAnalyzer()
        self._volatility_analyzer = VolatilityAnalyzer()

    def evaluate_condition(self, observations: List[MarketObservation]) -> MarketCondition:
        if not observations:
            return MarketCondition.Unknown

        trend_slope = self._trend_analyzer.analyze_trend(observations)
        vol = self._volatility_analyzer.analyze_volatility(observations)

        # Baseline classification framework
        if vol > 50.0:
            return MarketCondition.Volatile
        elif abs(trend_slope) > 1.5:
            return MarketCondition.Trending
        else:
            return MarketCondition.Ranging


class MarketResearchEngine(IResearchEngine):
    """Executes full research processing pipeline over requested assets."""

    def __init__(self, analyzer: IMarketAnalyzer) -> None:
        self._analyzer = analyzer

    def run_research(self, request: ResearchRequest) -> ResearchResult:
        # Mock observations mapping the request
        observations = [
            MarketObservation("obs-1", datetime.utcnow(), {"close": 100.0}),
            MarketObservation("obs-2", datetime.utcnow(), {"close": 105.0}),
            MarketObservation("obs-3", datetime.utcnow(), {"close": 102.0}),
        ]
        condition = self._analyzer.evaluate_condition(observations)

        # Build list of insights
        insights = [
            MarketInsight("ins-trend", datetime.utcnow(), "TrendStrength", 1.5, ConfidenceLevel(0.85)),
            MarketInsight("ins-vol", datetime.utcnow(), "StandardDeviation", 3.2, ConfidenceLevel(0.90)),
        ]

        return ResearchResult(
            result_id=f"res-{request.request_id}",
            request=request,
            market_condition=condition,
            insights=insights,
            confidence_score=ConfidenceLevel(0.88)
        )


class ResearchPipeline:
    """Schedules, runs, and stores results of various research analysis engines."""

    def __init__(self, engine: IResearchEngine) -> None:
        self._engine = engine
        self._cache: Dict[str, ResearchResult] = {}

    def execute_pipeline(self, requests: List[ResearchRequest]) -> List[ResearchResult]:
        results = []
        for req in requests:
            res = self._engine.run_research(req)
            self._cache[req.asset.id] = res
            results.append(res)
        return results

    def get_latest_result(self, asset_id: str) -> Optional[ResearchResult]:
        return self._cache.get(asset_id)
