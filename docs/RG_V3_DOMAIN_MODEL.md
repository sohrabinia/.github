# RG_V3 Core Domain Model Specification

---

### 1. Philosophy
The Core domain is represented as a technology-independent, database-agnostic domain layer. Domain entities inherit from `IEntity` which provides identity-based comparison (`__eq__` and `__hash__`), preventing structural property mismatch errors.

---

### 2. Core Entities
*   **Asset:** Tradeable financial instrument representing spot, futures, or derivatives.
*   **Market:** Exchange venue metadata detailing trading sessions.
*   **ResearchReport:** Consolidated results of market research with confidence scores.
*   **StrategyCandidate:** Abstract strategy evaluation wrapper.
*   **RiskAssessment:** Evaluated risk indicators.
*   **DecisionContext:** Full composite context representing all current state parameters before rebalancing.
*   **LearningFeedback:** Outcome telemetry.

---

### 3. Value Objects
*   **AssetSymbol:** Format-validated ticker (non-empty).
*   **CurrencyCode:** Format-validated ISO code (3 or 4 uppercase characters).
*   **Score:** Strict validation ceiling [0.0, 100.0].
*   **ConfidenceLevel:** Strict validation ceiling [0.0, 1.0].
*   **PriceSnapshot:** Represents normalized high, low, open, close, and volume.
