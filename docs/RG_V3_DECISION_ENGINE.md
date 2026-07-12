# RG_V3 Decision Intelligence Layer Specifications

---

### 1. Decision Engine Scope
The **Decision Intelligence Layer** is the central arbitration consensus layer. It merges Market, Research, Strategy, and Risk models to output a validated `DecisionResult`.

---

### 2. Decision States
Every rebalance flow culminates in one of the following states:
*   **Approved:** Validated and authorized for execution routing.
*   **Rejected:** Failed risk evaluation or invalidated context.
*   **ReviewRequired:** Out of boundary parameter requiring override or telemetry audit.
*   **NoAction:** Portfolio matches current targets, zero action required.
