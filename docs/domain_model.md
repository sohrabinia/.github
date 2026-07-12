# RG_V3 Core Domain Model

---

### 1. Domain Philosophy
The core philosophy of **RG_V3** centers on Domain-Driven Design (DDD) principles. The Core layer is the foundational bounded context, designed to represent financial intelligence concepts cleanly, immutably, and technology-independently. All domain entities derive from the `IEntity` contract, ensuring equality comparison is strictly identity-based, which prevents structural parameter mismatch errors during processing rebalances.

---

### 2. Entity Descriptions
Each entity in the platform possesses a unique identity and represents a core conceptual state:

*   **Asset:** Represents a tradeable financial instrument (e.g., BTC, AAPL). Identified by its Symbol.
*   **Market:** Represents a marketplace or exchange venue detailing session trading hours and market type.
*   **PriceSnapshot:** Represents normalized market price information (Open, High, Low, Close, Volume) at a specific point in time.
*   **MarketCondition:** Represents the classified state of a market (Trending, Ranging, Volatile, or Unknown) strictly as an enum classification.
*   **ResearchReport:** Synthesized report grouping an asset, market condition findings, and a verified model confidence score.
*   **StrategyCandidate:** Represents an abstract strategy concept candidate being evaluated for portfolio suitability.
*   **RiskAssessment:** Dynamic risk evaluation containing calculated risk scores and classified risk levels.
*   **DecisionContext:** Immutably aggregates all current pipeline parameters (Market Data, Research, Strategy, Risk) before decision consensus.
*   **DecisionResult:** Represents the finalized, explained decision result (Approved, Rejected, ReviewRequired, NoAction).
*   **LearningFeedback:** Ingests realized outcomes and execution metrics to suggest future model adjustments.

---

### 3. Value Objects
Value Objects are immutable, self-validating elements that have no identity. Their equality is determined strictly by their properties:
*   **AssetSymbol:** Self-validates symbol strings, preventing empty or whitespace-only inputs.
*   **CurrencyCode:** Restricts currency denominations strictly to 3 or 4 uppercase character ISO formats.
*   **Score:** Standardizes risk and evaluation parameters strictly on the scale [0.0, 100.0].
*   **ConfidenceLevel:** Constrains model confidence parameters strictly within the interval [0.0, 1.0].

---

### 4. Domain Events
*   **DomainEvent:** Immutably represents any state transition or occurrence (e.g. decision approved, feedback received) within the domain boundaries, holding a unique UUID and UTC timestamp.

---

### 5. Relationships & Pipeline Flow
The core entities map directly to the sequential stages of the APES-FIN pipeline. Raw market data ingested as a `PriceSnapshot` feeds into the research modules to generate `ResearchReport` reports. Strategy configurations (`StrategyCandidate`) are evaluated alongside exposures (`RiskAssessment`) within the `DecisionContext`. Finally, results are dispatched as `DecisionResult` and audited via `LearningFeedback` to continuously optimize system parameters.
