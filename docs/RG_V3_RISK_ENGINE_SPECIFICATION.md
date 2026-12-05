# RG_V3 Risk Engine Specification

---

### 1. Risk Engine Scope
The **Risk Intelligence Layer** enforces absolute capital safety, monitoring asset-level limits and analyzing overall portfolio exposure levels.

---

### 2. Capabilities
*   **Risk Profile Generation:** Outlines max drawdown and volatility limits via `RiskProfile` configurations.
*   **Exposure Analysis:** Tracks current asset weights and leverage levels via `ExposureModel`.
*   **Drawdown Analysis Framework:** Computes portfolio-level aggregate risk scores via the `PortfolioRiskEngine` and `BaseRiskEvaluator`.
