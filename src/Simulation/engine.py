"""
Simulation Foundation Layer.
Implements the historical replay architecture, scenario testing framework,
and performance evaluation framework.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List
from src.Core.domain import Asset
from src.Data.interfaces import MarketDataPoint, MarketDataRequest, MarketDataResponse


@dataclass(frozen=True)
class SimulationScenario:
    scenario_name: str
    price_multipliers: Dict[str, float] = field(default_factory=dict)
    description: str = ""


@dataclass(frozen=True)
class SimulationMetrics:
    total_trades_simulated: int
    winning_percentage: float
    simulated_max_drawdown: float
    realized_sharpe: float


class HistoricalReplayEngine:
    """Historical replay simulator executing over historical data ranges."""

    def __init__(self, historical_data: List[MarketDataPoint]) -> None:
        self._historical_data = sorted(historical_data, key=lambda x: x.timestamp)
        self._current_index = 0

    def has_next(self) -> bool:
        return self._current_index < len(self._historical_data)

    def step(self) -> MarketDataPoint:
        """Step forward and replay the next historical pricesnapshot."""
        if not self.has_next():
            raise IndexError("End of historical replay sequence.")
        pt = self._historical_data[self._current_index]
        self._current_index += 1
        return pt

    def reset(self) -> None:
        self._current_index = 0


class ScenarioTestingFramework:
    """Scenario testing framework simulating price shifts (e.g. Flash Crash, Bull Run)."""

    def apply_scenario(self, data_points: List[MarketDataPoint], scenario: SimulationScenario) -> List[MarketDataPoint]:
        perturbed_points = []
        for pt in data_points:
            multiplier = scenario.price_multipliers.get(pt.asset_id, 1.0)
            perturbed_points.append(
                MarketDataPoint(
                    asset_id=pt.asset_id,
                    timestamp=pt.timestamp,
                    open_price=pt.open_price * multiplier,
                    high_price=pt.high_price * multiplier,
                    low_price=pt.low_price * multiplier,
                    close_price=pt.close_price * multiplier,
                    volume=pt.volume
                )
            )
        return perturbed_points


class PerformanceEvaluationFramework:
    """Evaluates simulated rebalance outcomes to compile trading-adjusted metrics."""

    def evaluate_performance(self, simulated_pnl: List[float], max_drawdown: float) -> SimulationMetrics:
        total = len(simulated_pnl)
        wins = sum(1 for p in simulated_pnl if p > 0)
        win_pct = (wins / total * 100.0) if total > 0 else 0.0

        # Calculate Sharpe ratio from simulated pnl array
        mean_pnl = (sum(simulated_pnl) / total) if total > 0 else 0.0
        variance = (sum((p - mean_pnl) ** 2 for p in simulated_pnl) / total) if total > 0 else 1.0
        std_pnl = variance ** 0.5
        sharpe = (mean_pnl / std_pnl * 3.16) if std_pnl > 0 else 0.0  # scaled

        return SimulationMetrics(
            total_trades_simulated=total,
            winning_percentage=win_pct,
            simulated_max_drawdown=max_drawdown,
            realized_sharpe=sharpe
        )
