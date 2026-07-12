"""
Decision Intelligence Layer Foundation.
Takes dynamic input parameters (Market, Research, Strategy, Risk) and executes the
decision engine flow to yield a signed DecisionResult.
"""

from abc import ABC, abstractmethod
from src.Core.domain import DecisionContext, DecisionResult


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


class DecisionEnginePlaceholder(IDecisionEngine):
    """
    Standard implementation of IDecisionEngine as a production-grade placeholder.
    """

    def process_decision(self, context: DecisionContext) -> DecisionResult:
        """
        Baseline placeholder returning DecisionResult.NoAction.
        """
        if not context or not hasattr(context, "risk_assessment") or not context.risk_assessment:
            return DecisionResult.NoAction
        if context.risk_assessment.risk_level == "Critical":
            return DecisionResult.Rejected
        return DecisionResult.NoAction
