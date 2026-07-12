# RG_V3 APES-FIN Architecture Specifications

---

### 1. Module Responsibility Summary
*   **Core:** Shared base entities, events, value objects, enums, and exceptions.
*   **Data:** Normalizes raw price payloads, validates quality, and handles MT5, exchange, and file providers.
*   **Research:** Ingests observations to analyze trends, volatility spreads, and market regimes.
*   **Strategy:** Manages, scores, and ranks conceptual strategy suitability without trade heuristics.
*   **Risk:** Monitors drawdown thresholds and dynamic asset exposures to enforce system parameters.
*   **Decision:** Merges pipeline parameters to output explained rebalance decision results.
*   **Execution:** Interfaces orders cleanly using MT5 and Generic broker adapters.
*   **Learning:** Tracks execution slippage and publishes model-tuning improvement recommendations.
*   **Infrastructure:** Global configuration wrappers (`AppConfig`) and structured logging helpers.

---

### 2. Dependency Inversion & Unidirectional Pipeline
The architecture follows a strict unidirectional bottom-up dependency flow to satisfy Clean Architecture and APES-FIN guidelines:

```
Core ← Data ← Research ← Strategy ← Risk ← Decision ← Execution ← Learning
```

No module can import from a higher-level phase. Sub-modules interact strictly through abstract contracts, keeping external systems completely replaceable.
