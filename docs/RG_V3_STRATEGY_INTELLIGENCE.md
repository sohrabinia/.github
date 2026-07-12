# RG_V3 Strategy Intelligence Specifications

---

### 1. Strategy Engine Scope
The **Strategy Intelligence Layer** manages conceptual strategy definitions and evaluates their suitability against current market states without hardcoding BUY/SELL triggers.

---

### 2. Capabilities
*   **StrategyRegistry:** Registers, caches, and retrieves abstract strategy concepts.
*   **StrategyEvaluator:** Evaluates candidate concepts against the latest research reports and confidence scores.
*   **StrategyComparisonEngine:** Compares different candidate evaluations to rank them descending by suitabilities.
