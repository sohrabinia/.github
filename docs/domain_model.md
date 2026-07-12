# RG_V3 Bounded Context & Domain Models

---

### 1. Bounded Context & Aggregates
Our Core domain separates entities and immutable value objects to maintain semantic safety and structural invariants:

---

### 2. Domain Entities
*   **Asset:** Tradeable financial instrument representing spot, futures, or derivatives.
*   **Market:** Exchange session metadata.
*   **ResearchReport:** Multi-insight quantitative report compiled for an asset.
*   **StrategyCandidate:** Evaluation suitability state for a strategy concept.
*   **RiskAssessment:** Dynamic risk level evaluation.
*   **DecisionContext:** Consolidated context parameters before rebalancing.
*   **LearningFeedback:** Outcome telemetry.

---

### 3. Value Objects
*   **AssetSymbol:** Uppercase symbol format validation (e.g. BTC/USDT).
*   **CurrencyCode:** 3 or 4 character uppercase ISO code.
*   **Score:** Strict range constraint [0.0, 100.0].
*   **ConfidenceLevel:** Strict range constraint [0.0, 1.0].
*   **PriceSnapshot:** Normalized open-high-low-close-volume candle records.
