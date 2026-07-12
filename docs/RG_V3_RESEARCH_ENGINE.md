# RG_V3 Research Intelligence Layer Specifications

---

### 1. Research Engine Scope
The **Research Intelligence Layer** processes market observations to generate statistical, fundamental, and textual news sentiment indicators without making buy or sell predictions.

---

### 2. Domain Models
*   **MarketObservation:** Raw ingestion data point holding context.
*   **ResearchRequest:** Parameterized search request.
*   **MarketInsight:** Atomic indicator evaluation with a verified `ConfidenceLevel`.
*   **ResearchResult:** Comprehensive research output indicating `MarketCondition` and containing collected insights.
