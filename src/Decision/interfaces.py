"""
Decision Intelligence Layer.
Coordinates rebalancing triggers, evaluates composite contexts,
and explains decision reasoning cleanly with no automated execution.
"""

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any, Dict, List, Optional
from src.Core.domain import DecisionContext, DecisionResult, Asset, ResearchReport, StrategyCandidate, RiskAssessment
from src.Core.value_objects import PriceSnapshot


class IDecisionEngine(ABC):
    """
    Core Decision Engine contract. Resolves multiple input parameters and determines
    the dynamic approved/rejected status for execution dispatch.
    """

    @abstractmethod
    def process_decision(self, context: DecisionContext) -> DecisionResult:
        """
        Evaluate context inputs and output the final DecisionResult.
        """
        pass


class DecisionContextBuilder:
    """Assembles composite DecisionContext objects representing all active pipeline inputs."""

    def build_context(
        self,
        context_id: str,
        snapshot: PriceSnapshot,
        report: ResearchReport,
        candidate: StrategyCandidate,
        risk: RiskAssessment
    ) -> DecisionContext:
        return DecisionContext(
            _id=context_id,
            market_data=snapshot,
            research_results=report,
            strategy_evaluation=candidate,
            risk_assessment=risk
        )


class DecisionProcessor(IDecisionEngine):
    """
    Evaluates context, formulates decision, and explains reasoning.
    Enforces that execution is strictly abstract and explained.
    """

    def __init__(self) -> None:
        self._audit_log: List[Dict[str, Any]] = []

    def process_decision(self, context: DecisionContext) -> DecisionResult:
        reasoning = []
        is_rejected = False
        is_review = False

        # 1. Evaluate Risk Assessment
        risk_score = context.risk_assessment.risk_score.value
        risk_level = context.risk_assessment.risk_level
        reasoning.append(f"Risk analysis shows level {risk_level} with a score of {risk_score:.1f}/100.0.")

        if risk_level == "Critical":
            reasoning.append("Decision REJECTED because risk level is Critical.")
            is_rejected = True
        elif risk_level == "High":
            reasoning.append("Decision flagged for manual ReviewRequired because risk level is High.")
            is_review = True

        # 2. Evaluate Research Sentiment / Condition
        condition = context.research_results.market_condition.value
        confidence = context.research_results.confidence_score.value
        reasoning.append(f"Research indicates market condition is {condition} with {confidence*100:.1f}% confidence.")

        if condition == "Unknown":
            reasoning.append("Decision flagged for manual ReviewRequired due to Unknown market condition.")
            is_review = True

        # 3. Evaluate Strategy Candidate Status
        strategy_status = context.strategy_evaluation.evaluation_status
        reasoning.append(f"Strategy candidate status is {strategy_status}.")

        if strategy_status == "Rejected":
            reasoning.append("Decision REJECTED because strategy evaluation is Rejected.")
            is_rejected = True

        # Resolve state
        if is_rejected:
            result = DecisionResult.Rejected
        elif is_review:
            result = DecisionResult.ReviewRequired
        elif strategy_status == "Approved":
            result = DecisionResult.Approved
            reasoning.append("Decision APPROVED for routing execution.")
        else:
            result = DecisionResult.NoAction
            reasoning.append("No action required at this context state.")

        # Log decision telemetry for learning evolution
        self._audit_log.append({
            "context_id": context.id,
            "timestamp": datetime.utcnow(),
            "result": result.value,
            "reasoning_trail": " | ".join(reasoning)
        })

        return result

    def get_reasoning_trail(self, context_id: str) -> Optional[str]:
        """Fetch audit notes explaining decision result."""
        for log in self._audit_log:
            if log["context_id"] == context_id:
                return log["reasoning_trail"]
        return None
