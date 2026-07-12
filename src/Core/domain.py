"""
Domain models for the RG_V3 Autonomous Financial Intelligence Platform.
This file contains the fundamental data structures and state definitions used across the APES-FIN pipeline.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Dict, Any, List, Optional


class MarketSegment(Enum):
    EQUITIES = "EQUITIES"
    FIXED_INCOME = "FIXED_INCOME"
    CURRENCIES = "CURRENCIES"
    COMMODITIES = "COMMODITIES"
    DIGITAL_ASSETS = "DIGITAL_ASSETS"
    DERIVATIVES = "DERIVATIVES"


class OrderType(Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"
    STOP_LOSS = "STOP_LOSS"
    TAKE_PROFIT = "TAKE_PROFIT"
    TWAP = "TWAP"
    VWAP = "VWAP"


class OrderSide(Enum):
    ACQUIRE = "ACQUIRE"  # Buy/long entry or short cover
    LIQUIDATE = "LIQUIDATE"  # Sell/long exit or short entry


class OrderStatus(Enum):
    PENDING = "PENDING"
    SUBMITTED = "SUBMITTED"
    PARTIALLY_FILLED = "PARTIALLY_FILLED"
    FILLED = "FILLED"
    CANCELLED = "CANCELLED"
    REJECTED = "REJECTED"


class MarketRegime(Enum):
    TRENDING_BULLISH = "TRENDING_BULLISH"
    TRENDING_BEARISH = "TRENDING_BEARISH"
    MEAN_REVERTING_LOW_VOL = "MEAN_REVERTING_LOW_VOL"
    MEAN_REVERTING_HIGH_VOL = "MEAN_REVERTING_HIGH_VOL"
    ILLIQUID_CONSOLIDATION = "ILLIQUID_CONSOLIDATION"
    HIGH_VOLATILITY_BREAKOUT = "HIGH_VOLATILITY_BREAKOUT"


@dataclass(frozen=True)
class Instrument:
    symbol: str
    segment: MarketSegment
    base_currency: str
    quote_currency: str
    price_precision: int
    size_precision: int
    min_order_size: float
    tick_size: float
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Tick:
    timestamp: datetime
    symbol: str
    bid_price: float
    ask_price: float
    bid_size: float
    ask_size: float
    sequence_id: Optional[int] = None


@dataclass(frozen=True)
class Bar:
    timestamp: datetime
    symbol: str
    timeframe: str  # e.g., "1m", "5m", "1h", "1d"
    open_price: float
    high_price: float
    low_price: float
    close_price: float
    volume: float
    vwap: Optional[float] = None


@dataclass(frozen=True)
class ResearchInsight:
    insight_id: str
    timestamp: datetime
    symbol: str
    metric_name: str
    metric_value: float
    confidence_score: float  # Range: [0.0, 1.0]
    source_agent: str
    additional_data: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class ResearchReport:
    report_id: str
    timestamp: datetime
    insights: List[ResearchInsight]
    macro_regime: MarketRegime
    sentiment_score: float  # Range: [-1.0, 1.0]
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class StrategySignal:
    signal_id: str
    timestamp: datetime
    symbol: str
    strategy_id: str
    direction: float  # Scalar value indicating target posture (e.g. -1.0 to +1.0)
    confidence: float  # Range: [0.0, 1.0]
    horizon_seconds: float
    rationale: str
    features_used: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class StrategyInsight:
    insight_id: str
    timestamp: datetime
    signals: List[StrategySignal]
    portfolio_target_weights: Dict[str, float]  # Symbol -> Target Weight percentage
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RiskConstraint:
    constraint_id: str
    name: str
    threshold_value: float
    current_value: float
    is_violated: bool


@dataclass(frozen=True)
class RiskAssessment:
    assessment_id: str
    timestamp: datetime
    is_approved: bool
    risk_score: float  # Dynamic aggregate risk metric
    violated_constraints: List[RiskConstraint]
    adjusted_target_weights: Dict[str, float]  # Sized down/modified portfolio weights
    max_allowable_slippage_bps: float
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class DecisionDirective:
    directive_id: str
    timestamp: datetime
    symbol: str
    action_type: str  # e.g., "REBALANCE", "EMERGENCY_LIQUIDATE", "NO_ACTION"
    target_position_size: float
    execution_priority: float  # Range: [0.0, 1.0]
    notes: str


@dataclass(frozen=True)
class PortfolioDecision:
    decision_id: str
    timestamp: datetime
    directives: List[DecisionDirective]
    approved_by_risk: bool
    state_signature: str  # Hash or string representation of decision engine state
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Order:
    order_id: str
    client_order_id: str
    symbol: str
    side: OrderSide
    order_type: OrderType
    price: Optional[float]
    quantity: float
    cumulative_filled_quantity: float = 0.0
    average_fill_price: Optional[float] = None
    status: OrderStatus = OrderStatus.PENDING
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)


@dataclass(frozen=True)
class Position:
    symbol: str
    quantity: float  # Positive for long, negative for short
    average_entry_price: float
    current_price: float
    unrealized_pnl: float
    realized_pnl: float
    last_updated: datetime


@dataclass(frozen=True)
class ExecutionFill:
    fill_id: str
    order_id: str
    timestamp: datetime
    price: float
    quantity: float
    commission: float
    commission_asset: str
    venue_id: str


@dataclass(frozen=True)
class ExecutionResult:
    result_id: str
    order_id: str
    timestamp: datetime
    is_success: bool
    fills: List[ExecutionFill]
    slippage_bps: float
    error_message: Optional[str] = None


@dataclass(frozen=True)
class LearningFeedback:
    feedback_id: str
    timestamp: datetime
    decision_id: str
    horizon_realized_pnl: float
    execution_cost_bps: float
    risk_metric_deviation: float
    reward_metric: float  # Dynamic scalar reward for learning updates
    weights_delta: Dict[str, float] = field(default_factory=dict)


@dataclass(frozen=True)
class PerformanceMetrics:
    sharpe_ratio: float
    sortino_ratio: float
    max_drawdown_bps: float
    win_rate: float
    profit_factor: float
    total_trades: int
    metadata: Dict[str, Any] = field(default_factory=dict)
