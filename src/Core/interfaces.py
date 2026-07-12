"""
Core abstractions and interface specifications for the RG_V3 Autonomous Financial Intelligence Platform.
These interfaces dictate the APES-FIN processing pipeline and promote strict decoupled architecture.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional, Callable, Awaitable
from src.Core.domain import (
    Tick,
    Bar,
    Instrument,
    ResearchReport,
    ResearchInsight,
    StrategyInsight,
    StrategySignal,
    RiskAssessment,
    PortfolioDecision,
    Order,
    Position,
    ExecutionResult,
    LearningFeedback,
)


class IMarketDataFetcher(ABC):
    """
    Abstractions for historical data acquisition across multiple timeframes.
    """

    @abstractmethod
    def fetch_historical_bars(
        self, symbol: str, timeframe: str, limit: int = 1000
    ) -> List[Bar]:
        """Fetch historical bar/candle data for a given symbol."""
        pass

    @abstractmethod
    def fetch_historical_ticks(
        self, symbol: str, limit: int = 1000
    ) -> List[Tick]:
        """Fetch historical granular tick-by-tick data."""
        pass


class IMarketDataStreamer(ABC):
    """
    Abstractions for real-time market data subscriptions and streams.
    """

    @abstractmethod
    def subscribe_ticks(
        self, symbols: List[str], callback: Callable[[Tick], None]
    ) -> None:
        """Subscribe to real-time tick feeds for a list of symbols."""
        pass

    @abstractmethod
    def subscribe_bars(
        self, symbols: List[str], timeframe: str, callback: Callable[[Bar], None]
    ) -> None:
        """Subscribe to real-time bar/candle feeds for a list of symbols and timeframe."""
        pass

    @abstractmethod
    def unsubscribe(self, symbols: List[str]) -> None:
        """Unsubscribe from the stream for a list of symbols."""
        pass


class IMarketDataStorage(ABC):
    """
    Abstractions for market data persistence.
    """

    @abstractmethod
    def save_ticks(self, ticks: List[Tick]) -> bool:
        """Persist a list of granular tick events."""
        pass

    @abstractmethod
    def save_bars(self, bars: List[Bar]) -> bool:
        """Persist a list of candle bars."""
        pass

    @abstractmethod
    def query_latest_bars(self, symbol: str, timeframe: str, limit: int) -> List[Bar]:
        """Retrieve the latest cached candle bars."""
        pass


class IResearchAgent(ABC):
    """
    An independent research entity generating micro/macro financial insights.
    Can represent NLP agents, sentiment analyzers, statistical model forecasters, etc.
    """

    @property
    @abstractmethod
    def agent_id(self) -> str:
        """Return the unique identifier of the research agent."""
        pass

    @abstractmethod
    def generate_insights(self, context: Dict[str, Any]) -> List[ResearchInsight]:
        """Analyze current market data, sentiment, or indicators to yield insights."""
        pass


class IResearchCoordinator(ABC):
    """
    Aggregator of all active research agent insights to synthesize a cohesive ResearchReport.
    """

    @abstractmethod
    def register_agent(self, agent: IResearchAgent) -> None:
        """Register a research agent to the intelligence pool."""
        pass

    @abstractmethod
    def synthesize_research(self) -> ResearchReport:
        """Execute and coordinate registered agents to produce a unified report."""
        pass


class IStrategyGenerator(ABC):
    """
    Generates alpha trading signals and targets based on coordinated research reports.
    """

    @property
    @abstractmethod
    def strategy_id(self) -> str:
        """Return the unique identifier of the strategy generator."""
        pass

    @abstractmethod
    def process_research(self, report: ResearchReport) -> StrategyInsight:
        """Consume research reports and construct asset allocations/portfolio target weights."""
        pass


class IRiskArbiter(ABC):
    """
    Evaluates StrategyInsights against capital constraints, leverage bounds, drawdown limits, and exposure bounds.
    """

    @abstractmethod
    def evaluate_risk(self, strategy_insight: StrategyInsight) -> RiskAssessment:
        """Verify, constrain, or scale portfolio targets according to active risk policies."""
        pass


class IDecisionEngine(ABC):
    """
    The final consensus and state transition layer. Resolves risk adjustments,
    compares state signatures, and formats concrete directives for execution.
    """

    @abstractmethod
    def resolve_decision(
        self, assessment: RiskAssessment, current_positions: List[Position]
    ) -> PortfolioDecision:
        """Arbitrate between risk-adjusted targets and current portfolio state to output decisions."""
        pass


class IExecutionRouter(ABC):
    """
    Translates PortfolioDecisions into exchange-specific orders, manages smart order routing,
    and coordinates order lifecycles across multiple venues.
    """

    @abstractmethod
    def execute_decision(self, decision: PortfolioDecision) -> List[Order]:
        """Submit concrete orders to routing venues based on the portfolio decision."""
        pass

    @abstractmethod
    def get_order_status(self, order_id: str) -> Order:
        """Query state and fill parameters of a specific order."""
        pass

    @abstractmethod
    def cancel_order(self, order_id: str) -> bool:
        """Request immediate order cancellation."""
        pass


class ILearningOptimizer(ABC):
    """
    Closes the feedback loop. Receives realized outputs of execution and market response
    to adjust agent confidence, model weights, and hyper-parameters.
    """

    @abstractmethod
    def record_feedback(self, feedback: LearningFeedback) -> None:
        """Log performance and execution parameters to optimize component parameters dynamically."""
        pass

    @abstractmethod
    def optimize_system_weights(self) -> Dict[str, Any]:
        """Trigger hyperparameter, policy, or strategy model optimization."""
        pass
