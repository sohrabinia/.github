"""
Comprehensive verification test suite for the RG_V3 Autonomous Financial Intelligence Platform.
Validates all domain layers, pipeline processors, validation ranges, logic models, and exception cases.
"""

import unittest
from datetime import datetime

# Core Modules
from src.Core.base import IEntity, IAggregateRoot
from src.Core.domain import (
    Asset,
    Market,
    ResearchReport,
    StrategyCandidate,
    RiskAssessment,
    DecisionContext,
    DecisionResult,
    LearningFeedback,
)
from src.Core.value_objects import (
    AssetSymbol,
    CurrencyCode,
    Score,
    ConfidenceLevel,
    PriceSnapshot,
    MarketCondition,
    InvalidValueObjectException,
)

# Data Layer Modules
from src.Data.interfaces import (
    MarketDataPoint,
    MarketDataRequest,
    MarketDataResponse,
    DataNormalizer,
    DataValidator,
    DataQualityChecker,
    MarketDataService,
    MetaTrader5DataProvider,
    ExchangeDataProvider,
    FileDataProvider,
)

# Research Layer Modules
from src.Research.interfaces import (
    MarketObservation,
    ResearchRequest,
    ResearchResult,
    MarketInsight,
    TrendAnalyzer,
    VolatilityAnalyzer,
    MarketAnalyzer,
    MarketResearchEngine,
    ResearchPipeline,
)

# Strategy Layer Modules
from src.Strategy.interfaces import (
    StrategyDefinition,
    StrategyScore,
    StrategyEvaluation,
    StrategyRegistry,
    BaseStrategyEvaluator,
    StrategyComparisonEngine,
)

# Risk Layer Modules
from src.Risk.interfaces import (
    RiskProfile,
    ExposureModel,
    PortfolioRisk,
    BaseRiskAnalyzer,
    BaseRiskEvaluator,
    PortfolioRiskEngine,
)

# Decision Layer Modules
from src.Decision.interfaces import (
    DecisionContextBuilder,
    DecisionProcessor,
)

# Simulation Layer Modules
from src.Simulation.engine import (
    HistoricalReplayEngine,
    ScenarioTestingFramework,
    PerformanceEvaluationFramework,
    SimulationScenario,
)

# Learning Layer Modules
from src.Learning.interfaces import (
    PerformanceRecord,
    ImprovementSuggestion,
    LearningProcessor,
    PerformanceAnalyzer,
    OptimizationEngine,
    ImprovementTracker,
)


class TestRGV3AutonomousPlatform(unittest.TestCase):
    def setUp(self) -> None:
        self.symbol = AssetSymbol("BTC/USDT")
        self.currency = CurrencyCode("USDT")
        self.asset = Asset(
            _id="asset-btc",
            symbol=self.symbol,
            name="Bitcoin Spot",
            asset_type="Crypto",
            market="Binance",
            currency=self.currency
        )
        self.market = Market(
            _id="mkt-binance",
            name="Binance Exchange",
            market_type="SPOT",
            trading_hours="24/7"
        )

    def test_data_layer_ingestion_and_normalization(self) -> None:
        """Verify Data Normalizer parses raw dicts and Data Validator checks quality bounds."""
        normalizer = DataNormalizer()
        validator = DataValidator()
        quality_checker = DataQualityChecker()

        raw_payload = {
            "asset_id": "asset-btc",
            "open": "50000.0",
            "high": "51000.0",
            "low": "49000.0",
            "close": "50500.0",
            "volume": "1500.5"
        }

        pt = normalizer.normalize(raw_payload)
        self.assertEqual(pt.asset_id, "asset-btc")
        self.assertEqual(pt.close_price, 50500.0)
        self.assertTrue(validator.validate(pt))

        # Test validation failures
        invalid_pt = MarketDataPoint("asset-btc", datetime.utcnow(), 10.0, 12.0, 15.0, 11.0, 100.0) # low > high
        self.assertFalse(validator.validate(invalid_pt))

        # Test Quality Checker
        report = quality_checker.check_quality([pt, invalid_pt])
        self.assertEqual(report.total_records, 2)
        self.assertEqual(report.valid_records, 1)
        self.assertEqual(report.invalid_records, 1)
        self.assertEqual(len(report.warnings), 1)

    def test_research_analyzer_regime_classification(self) -> None:
        """Verify Trend, Volatility and Market Regime classifier evaluate conditions correctly."""
        analyzer = MarketAnalyzer()

        # Bullish trending observations
        trending_obs = [
            MarketObservation("obs-1", datetime.utcnow(), {"close": 100.0}),
            MarketObservation("obs-2", datetime.utcnow(), {"close": 105.0}),
            MarketObservation("obs-3", datetime.utcnow(), {"close": 110.0}),
        ]
        condition = analyzer.evaluate_condition(trending_obs)
        self.assertEqual(condition, MarketCondition.Trending)

        # High Volatility observations
        volatile_obs = [
            MarketObservation("obs-1", datetime.utcnow(), {"close": 100.0}),
            MarketObservation("obs-2", datetime.utcnow(), {"close": 200.0}),
            MarketObservation("obs-3", datetime.utcnow(), {"close": 50.0}),
        ]
        condition_vol = analyzer.evaluate_condition(volatile_obs)
        self.assertEqual(condition_vol, MarketCondition.Volatile)

    def test_strategy_and_comparison(self) -> None:
        """Verify registry, scoring, and comparison sorting ranks candidate suitability."""
        registry = StrategyRegistry()
        evaluator = BaseStrategyEvaluator()
        comparison_engine = StrategyComparisonEngine()

        def_trend = StrategyDefinition("strat-1", "Trend Following Momentum")
        def_range = StrategyDefinition("strat-2", "Mean Reversion Range")
        registry.register_strategy(def_trend)
        registry.register_strategy(def_range)

        # Research report showing Trending market condition
        report = ResearchReport(
            _id="rep-123",
            asset=self.asset,
            created_at=datetime.utcnow(),
            market_condition=MarketCondition.Trending,
            findings={},
            confidence_score=ConfidenceLevel(0.85)
        )

        eval_trend = evaluator.evaluate_strategy(def_trend, report)
        eval_range = evaluator.evaluate_strategy(def_range, report)

        self.assertTrue(eval_trend.is_qualified)
        self.assertFalse(eval_range.is_qualified)

        ranked = comparison_engine.compare_candidates([eval_range, eval_trend])
        self.assertEqual(ranked[0].strategy_id, "strat-1")  # Trend Following should rank first

    def test_decision_processing_with_explained_reasoning(self) -> None:
        """Verify DecisionProcessor evaluates contexts, marks Critical risks as Rejected, and explains reasoning."""
        builder = DecisionContextBuilder()
        processor = DecisionProcessor()

        # Build valid parameters
        snapshot = PriceSnapshot("asset-btc", datetime.utcnow(), 100.0, 105.0, 95.0, 102.0, 100.0)
        report = ResearchReport("rep-btc", self.asset, datetime.utcnow(), MarketCondition.Trending, {}, ConfidenceLevel(0.85))
        candidate = StrategyCandidate("strat-btc", "Trend concept", "description", datetime.utcnow(), "Approved")

        # Scenario A: Critical Risk Assessment
        risk_crit = RiskAssessment("risk-btc", self.asset, Score(85.0), "Critical", datetime.utcnow())
        ctx_crit = builder.build_context("ctx-crit", snapshot, report, candidate, risk_crit)

        res_crit = processor.process_decision(ctx_crit)
        self.assertEqual(res_crit, DecisionResult.Rejected)

        trail_crit = processor.get_reasoning_trail("ctx-crit")
        self.assertIsNotNone(trail_crit)
        self.assertIn("Critical", trail_crit)
        self.assertIn("REJECTED", trail_crit)

        # Scenario B: Low Risk Assessment
        risk_low = RiskAssessment("risk-btc-low", self.asset, Score(15.0), "Low", datetime.utcnow())
        ctx_low = builder.build_context("ctx-low", snapshot, report, candidate, risk_low)

        res_low = processor.process_decision(ctx_low)
        self.assertEqual(res_low, DecisionResult.Approved)

        trail_low = processor.get_reasoning_trail("ctx-low")
        self.assertIn("APPROVED", trail_low)

    def test_simulation_framework(self) -> None:
        """Verify HistoricalReplayEngine, ScenarioTestingFramework, and PerformanceEvaluationFramework."""
        data_points = [
            MarketDataPoint("asset-btc", datetime.utcnow(), 100.0, 105.0, 95.0, 100.0, 1000.0),
            MarketDataPoint("asset-btc", datetime.utcnow(), 105.0, 110.0, 102.0, 108.0, 1200.0),
        ]

        # Test Replay
        replay = HistoricalReplayEngine(data_points)
        self.assertTrue(replay.has_next())
        first = replay.step()
        self.assertEqual(first.open_price, 100.0)
        self.assertTrue(replay.has_next())
        second = replay.step()
        self.assertEqual(second.open_price, 105.0)
        self.assertFalse(replay.has_next())

        # Test Scenario Perturbation
        scenario = SimulationScenario("Flash Crash", {"asset-btc": 0.5})
        testing_framework = ScenarioTestingFramework()
        perturbed = testing_framework.apply_scenario(data_points, scenario)
        self.assertEqual(perturbed[0].open_price, 50.0)
        self.assertEqual(perturbed[1].open_price, 52.5)

        # Test Performance Evaluator
        eval_framework = PerformanceEvaluationFramework()
        metrics = eval_framework.evaluate_performance([10.0, -5.0, 15.0], 5.0)
        self.assertEqual(metrics.total_trades_simulated, 3)
        self.assertGreater(metrics.winning_percentage, 66.0)

    def test_learning_feedback_and_optimization(self) -> None:
        """Verify LearningProcessor parses feedback and OptimizationEngine generates parameter delta recommendations."""
        processor = LearningProcessor()
        optimizer = OptimizationEngine()
        tracker = ImprovementTracker()

        feedback = LearningFeedback(
            _id="feed-1",
            source="asset-btc",
            created_at=datetime.utcnow(),
            outcome="slippage:20.5|pnl:75.0",
            notes="Rebalance execute output notes"
        )

        record = processor.ingest_feedback(feedback)
        self.assertEqual(record.asset_id, "asset-btc")
        self.assertEqual(record.slippage_avg_bps, 20.5)

        suggestions = optimizer.generate_tuning_suggestions([record])
        self.assertEqual(len(suggestions), 1)
        self.assertEqual(suggestions[0].component_name, "ExecutionRouter")
        self.assertIn("max_slippage_bps", suggestions[0].parameter_delta)

        # Track and apply
        tracker.track_suggestion(suggestions[0])
        self.assertTrue(tracker.apply_suggestion("sug-slip-opt"))


if __name__ == "__main__":
    unittest.main()
