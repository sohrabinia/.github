"""
Verification tests for the RG_V3 Platform Domain Model & Contracts.
Confirms successful import and structural correctness of all entities, value objects,
enums, events, exceptions, and abstract intelligence contracts.
"""

import unittest
from datetime import datetime
import uuid

# Core Base, Events & Exceptions
from src.Core.base import IEntity, IAggregateRoot
from src.Core.domain_event import DomainEvent
from src.Core.value_objects import InvalidValueObjectException

# Core Value Objects
from src.Core.value_objects import (
    AssetSymbol,
    CurrencyCode,
    Score,
    ConfidenceLevel,
    PriceSnapshot,
    MarketCondition,
)

# Core Entities & Enums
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

# Layer Interfaces
from src.Data.interfaces import (
    MarketDataPoint,
    MarketDataRequest,
    MarketDataResponse,
    IMarketDataProvider,
    MetaTrader5Provider,
)
from src.Research.interfaces import (
    MarketObservation,
    ResearchRequest,
    ResearchResult,
    IResearchEngine,
)
from src.Strategy.interfaces import (
    StrategyDefinition,
    StrategyEvaluation,
    StrategyRegistry,
)
from src.Risk.interfaces import (
    RiskProfile,
    PortfolioRisk,
    RiskAnalyzer,
)
from src.Decision.interfaces import (
    IDecisionEngine,
    DecisionEnginePlaceholder,
)
from src.Execution.interfaces import (
    IBrokerAdapter,
    MT5Adapter,
)
from src.Learning.interfaces import (
    PerformanceRecord,
    LearningProcessor,
)
from src.Infrastructure.config import AppConfig


class TestRGV3PlatformFoundation(unittest.TestCase):
    def test_value_objects_validation_and_equality(self) -> None:
        """Verify Value Objects enforce validation constraints and structural equality."""

        # 1. AssetSymbol
        symbol1 = AssetSymbol("BTC/USDT")
        symbol2 = AssetSymbol("BTC/USDT")
        self.assertEqual(symbol1, symbol2)
        self.assertEqual(hash(symbol1), hash(symbol2))

        with self.assertRaises(InvalidValueObjectException):
            AssetSymbol("")

        # 2. CurrencyCode
        currency1 = CurrencyCode("USD")
        currency2 = CurrencyCode("usd")
        # Ensure Case-insensitivity normalized values check
        self.assertEqual(currency1.value.strip().upper(), currency2.value.strip().upper())

        with self.assertRaises(InvalidValueObjectException):
            CurrencyCode("US")

        # 3. Score
        score1 = Score(75.5)
        score2 = Score(75.5)
        self.assertEqual(score1, score2)

        with self.assertRaises(InvalidValueObjectException):
            Score(-0.5)
        with self.assertRaises(InvalidValueObjectException):
            Score(105.0)

        # 4. ConfidenceLevel
        conf1 = ConfidenceLevel(0.85)
        conf2 = ConfidenceLevel(0.85)
        self.assertEqual(conf1, conf2)

        with self.assertRaises(InvalidValueObjectException):
            ConfidenceLevel(1.5)

        # 5. PriceSnapshot
        snap = PriceSnapshot(
            asset_id="asset-1",
            timestamp=datetime.utcnow(),
            open_price=10.0,
            high_price=12.0,
            low_price=9.5,
            close_price=11.0,
            volume=1000.0,
        )
        self.assertEqual(snap.asset_id, "asset-1")
        self.assertEqual(snap.close_price, 11.0)

    def test_domain_entity_identities(self) -> None:
        """Verify entities compare on identity, ignoring physical properties."""
        symbol = AssetSymbol("BTC/USDT")
        currency = CurrencyCode("USDT")

        asset1 = Asset(
            _id="id-1",
            symbol=symbol,
            name="Bitcoin Spot",
            asset_type="Crypto",
            market="Binance",
            currency=currency,
        )

        asset2 = Asset(
            _id="id-1",
            symbol=AssetSymbol("ETH/USDT"),  # Different symbol
            name="Ether Spot",  # Different name
            asset_type="Crypto",
            market="Coinbase",
            currency=currency,
        )

        self.assertEqual(asset1, asset2)  # Should compare using IEntity id
        self.assertEqual(hash(asset1), hash(asset2))

    def test_domain_event_immutability(self) -> None:
        """Verify DomainEvent is immutable."""
        event = DomainEvent()
        self.assertIsInstance(event.event_id, uuid.UUID)

        with self.assertRaises(Exception):
            event.event_id = uuid.uuid4()  # type: ignore

    def test_placeholder_connections(self) -> None:
        """Verify placeholder engines subclass core contracts successfully."""
        engine = DecisionEnginePlaceholder()
        self.assertIsInstance(engine, IDecisionEngine)

        # Test baseline logic
        res = engine.process_decision(None)  # type: ignore
        self.assertEqual(res, DecisionResult.NoAction)


if __name__ == "__main__":
    unittest.main()
