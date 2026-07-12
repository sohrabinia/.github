"""
Interfaces and abstractions for the Research Intelligence Layer.
Provides structure for highly decoupled NLP, fundamental, and quantitative research agents.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any
from src.Core.domain import ResearchReport, ResearchInsight
from src.Core.interfaces import IResearchAgent, IResearchCoordinator


class INaturalLanguageAgent(IResearchAgent, ABC):
    """
    Specialized Research Agent that processes textual feeds (News, SEC Filings, Social Media)
    to perform sentiment classification and semantic relevance extraction.
    """

    @abstractmethod
    def ingest_text(self, text: str, source: str, metadata: Dict[str, Any]) -> ResearchInsight:
        """Process unstructured text to extract structured sentiment metrics and semantic vectors."""
        pass


class IQuantitativeAgent(IResearchAgent, ABC):
    """
    Specialized Research Agent executing statistical, econometric, or ML features
    (e.g., cointegration, statistical arbitrage features, order book imbalance).
    """

    @abstractmethod
    def compute_features(self, symbol: str) -> Dict[str, float]:
        """Generate quantitative features representing micro-structure or statistical properties."""
        pass


class IFundamentalAgent(IResearchAgent, ABC):
    """
    Specialized Research Agent processing corporate balance sheets, earnings reports,
    and macroeconomic indicators (GDP, CPI, Fed interest rates).
    """

    @abstractmethod
    def analyze_financials(self, symbol: str) -> ResearchInsight:
        """Process filings and macro announcements to produce valuation or stability indices."""
        pass
