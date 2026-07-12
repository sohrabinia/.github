"""
Import and basic instantiation tests for the RG_V3 platform.
Ensures that all domain models, configuration managers, loggers, and interface protocols
can be imported and inherited without raising exceptions.
"""

import unittest
from datetime import datetime
from src.Core.domain import (
    Tick,
    Bar,
    MarketSegment,
    OrderSide,
    OrderType,
    OrderStatus,
    MarketRegime,
    Instrument,
    ResearchInsight,
    ResearchReport,
    StrategySignal,
    StrategyInsight,
    RiskConstraint,
    RiskAssessment,
    DecisionDirective,
    PortfolioDecision,
    Order,
    Position,
    ExecutionFill,
    ExecutionResult,
    LearningFeedback,
    PerformanceMetrics,
)
from src.Core.interfaces import (
    IMarketDataFetcher,
    IMarketDataStreamer,
    IMarketDataStorage,
    IResearchAgent,
    IResearchCoordinator,
    IStrategyGenerator,
    IRiskArbiter,
    IDecisionEngine,
    IExecutionRouter,
    ILearningOptimizer,
)
from src.Data.interfaces import (
    IInstrumentRegistry,
    IMarketDataPipeline,
)
from src.Research.interfaces import (
    INaturalLanguageAgent,
    IQuantitativeAgent,
    IFundamentalAgent,
)
from src.Strategy.interfaces import (
    IRegimeClassifier,
    IPortfolioOptimizer,
    IMultiTimeframeStrategy,
)
from src.Risk.interfaces import (
    IRiskPolicy,
    IVolatilityModel,
    IPowerArbiter,
)
from src.Decision.interfaces import (
    IDecisionStateMachine,
    IEmergencyCircuitBreaker,
    IConsensusArbiter,
)
from src.Execution.interfaces import (
    IVenueClient,
    ISmartOrderRouter,
    ILatencyTracker,
)
from src.Learning.interfaces import (
    IPerformanceMetricsCalculator,
    IFeatureStore,
    IHyperparameterTuner,
)
from src.Infrastructure.config import AppConfig
from src.Infrastructure.logging import setup_logger


class TestImportsAndAbstractions(unittest.TestCase):
    def test_domain_model_instantiation(self) -> None:
        """Verify that Core domain dataclasses instantiate cleanly with valid typing."""
        now = datetime.utcnow()

        # Test Tick
        tick = Tick(timestamp=now, symbol="BTC/USDT", bid_price=50000.0, ask_price=50001.0, bid_size=1.2, ask_size=0.8)
        self.assertEqual(tick.symbol, "BTC/USDT")
        self.assertEqual(tick.bid_price, 50000.0)

        # Test Bar
        bar = Bar(timestamp=now, symbol="BTC/USDT", timeframe="1h", open_price=49000.0, high_price=50500.0, low_price=48900.0, close_price=50000.0, volume=150.5)
        self.assertEqual(bar.timeframe, "1h")
        self.assertEqual(bar.close_price, 50000.0)

        # Test Instrument
        instrument = Instrument(
            symbol="ETH/USDT",
            segment=MarketSegment.DIGITAL_ASSETS,
            base_currency="ETH",
            quote_currency="USDT",
            price_precision=2,
            size_precision=4,
            min_order_size=0.01,
            tick_size=0.01,
        )
        self.assertEqual(instrument.segment, MarketSegment.DIGITAL_ASSETS)

        # Test PerformanceMetrics
        metrics = PerformanceMetrics(
            sharpe_ratio=2.5,
            sortino_ratio=3.1,
            max_drawdown_bps=250.0,
            win_rate=0.62,
            profit_factor=1.8,
            total_trades=150,
        )
        self.assertEqual(metrics.sharpe_ratio, 2.5)

    def test_interface_compliance(self) -> None:
        """Verify we can inherit from and implement abstract interfaces from src.Core.interfaces."""

        class MockResearchAgent(IResearchAgent):
            @property
            def agent_id(self) -> str:
                return "MockNLP_01"

            def generate_insights(self, context: dict) -> list:
                return [
                    ResearchInsight(
                        insight_id="ins_01",
                        timestamp=datetime.utcnow(),
                        symbol="AAPL",
                        metric_name="sentiment",
                        metric_value=0.75,
                        confidence_score=0.85,
                        source_agent="MockNLP_01"
                    )
                ]

        agent = MockResearchAgent()
        self.assertEqual(agent.agent_id, "MockNLP_01")
        insights = agent.generate_insights({})
        self.assertEqual(len(insights), 1)
        self.assertEqual(insights[0].symbol, "AAPL")

    def test_module_specific_interfaces(self) -> None:
        """Ensure all layer-specific specialized interfaces are cleanly defined and inherit successfully."""

        # Test Data interface usage
        class MockInstrumentRegistry(IInstrumentRegistry):
            def register_instrument(self, instrument: Instrument) -> None:
                pass
            def get_instrument(self, symbol: str) -> Instrument:
                return None  # type: ignore
            def get_all_instruments(self) -> list:
                return []

        self.assertIsInstance(MockInstrumentRegistry(), IInstrumentRegistry)

        # Test Strategy interface usage
        class MockRegimeClassifier(IRegimeClassifier):
            def classify_regime(self, context: dict) -> MarketRegime:
                return MarketRegime.TRENDING_BULLISH

        classifier = MockRegimeClassifier()
        self.assertEqual(classifier.classify_regime({}), MarketRegime.TRENDING_BULLISH)

        # Test Risk interface usage
        class MockVolatilityModel(IVolatilityModel):
            def calculate_var(self, positions: list, confidence_level: float = 0.99) -> float:
                return 0.05
            def calculate_expected_shortfall(self, positions: list, confidence_level: float = 0.99) -> float:
                return 0.08

        self.assertEqual(MockVolatilityModel().calculate_var([]), 0.05)

    def test_infrastructure_config(self) -> None:
        """Verify configurations can be initialized and formatted."""
        config = AppConfig(env="TESTING")
        self.assertEqual(config.env, "TESTING")
        self.assertTrue(config.debug)

        serialized = config.dump_config()
        self.assertEqual(serialized["env"], "TESTING")
        self.assertIn("max_portfolio_leverage", serialized)

    def test_structured_logger(self) -> None:
        """Verify structured logging can be safely initialized."""
        logger = setup_logger("TestPlatform", emit_json=True)
        self.assertEqual(logger.name, "TestPlatform")

        # Test logging output triggers no errors
        logger.info("Structured import verification complete.")


if __name__ == "__main__":
    unittest.main()
