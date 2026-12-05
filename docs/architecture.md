# RG_V3 APES-FIN Architecture

---

### 1. Overall Architecture Overview
The **RG_V3** platform is engineered using the **APES-FIN** standard, which applies Clean Architecture and Domain-Driven Design (DDD) to financial intelligence. It ensures complete modular separation of concerns, technology independence, and robust safety controls.

---

### 2. Module Responsibilities
Each directory within the system governs a distinct pipeline or cross-cutting phase:

*   **Core:** The leaf-level layer defining shared base entities, enums, value objects, exceptions, and base interface abstractions. It possesses absolutely zero dependencies on higher layers.
*   **Data:** Normalizes raw price payloads, validates ingested quality indices, and manages MetaTrader 5, exchange, and file provider adapter implementations.
*   **Research:** Ingests observations and snaps to formulate trends, volatility indices, and market condition classifications.
*   **Strategy:** Registers strategy definitions, evaluates concept candidates, and ranks overall suitabilities.
*   **Risk:** Manages asset limits, tracks dynamic exposures, and applies drawdown ceilings.
*   **Decision:** Combines context parameters (Market, Research, Strategy, Risk) to yield explained rebalance decision outputs.
*   **Execution:** Coordinates order routing and tracking via broker adapters.
*   **Learning:** Collects outcome telemetry and publishes parameterized model-tuning suggestions.
*   **Infrastructure:** Global config wrappers (`AppConfig`) and centralized structured loggers.

---

### 3. Clean Architecture & Separation of Concerns
Modules interact solely through abstract interfaces. Implementation details (such as database queries, socket connection paths, and broker APIs) are isolated from core business logic, preventing implementation leakage and enforcing a zero-trust decoupling.

---

### 4. Dependency Rules & Pipeline Direction
Unidirectional dependency directions are strictly maintained:

```
Core ← Data ← Research ← Strategy ← Risk ← Decision ← Execution ← Learning
```

No module can import from a higher-level phase. Sub-modules depend solely on Core and their immediate predecessors, ensuring no circular dependencies can occur.

---

### 5. Replaceable Infrastructure Philosophy
Infrastructure layers (e.g. logging and configs) are treated as pluggable details. This allows swapping data sources or exchanges (such as from MT5 to direct spot APIs) by simply writing new provider adapter instances conforming to the core interfaces, with zero impact on the core intelligence of the platform.
