# RG_V3 APES-FIN Architecture Specifications

---

### 1. Dependency DAG (Directed Acyclic Graph)
To enforce strict decoupling, RG_V3 enforces a strict bottom-up dependency hierarchy:

```
Core
 ↑
Data
 ↑
Research
 ↑
Strategy
 ↑
Risk
 ↑
Decision
 ↑
Execution
 ↑
Learning
```

1.  **Core** has absolutely zero dependencies.
2.  **Infrastructure** (Config/Logging) is a cross-cutting concern that wraps around other layers, keeping adapters completely replaceable.
3.  **Data** depends strictly on Core.
4.  Each subsequent layer imports from Core and the layer immediately below it, ensuring a strict unidirectional flow of domain data and eliminating circular loops.

---

### 2. Separation of Concerns
Each module is governed by a singular, clearly defined business responsibility:
*   **Core:** Represents the shared vocabulary, base entities, enums, value objects, and baseline exception contracts.
*   **Data:** Acquires, validates, and normalizes raw ticks and candlesticks into uniform data points.
*   **Research:** Ingests market observations to evaluate sentiment and compute confidence-scored insights.
*   **Strategy:** Evaluates strategy candidates against research outputs without implementing hardcoded trading triggers.
*   **Risk:** Enforces maximum leverage, exposure ceilings, and drawdown caps, scaling back proposals before execution.
*   **Decision:** Acts as the central rebalance arbiter. Integrates all pipeline parameters and returns a signed `DecisionResult` state.
*   **Execution:** Coordinates broker adapters and places orders using smart routers with zero broker lock-in.
*   **Learning:** Evaluates performance feedback loops and provides parameters to fine-tune active strategies.
