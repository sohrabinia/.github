# RG_V3 Architecture & Technical Specifications

---

### 1. Module Responsibilities
Each directory within the `src/` hierarchy represents an isolated sub-system of the APES-FIN pipeline, governed by explicit interface specifications:

#### A. Core (`src/Core/`)
*   **Responsibility:** Declares the shared domain entities, structures, custom types, and base interfaces that connect all modules.
*   **Key Files:**
    *   `domain.py`: Dataclasses modeling data elements (e.g. `Tick`, `Bar`, `Order`, `Position`, `StrategyInsight`, `RiskAssessment`).
    *   `interfaces.py`: Abstract Base Classes (ABCs) modeling the communication contracts of the system.
*   **Rules:** Zero external network or storage dependencies. Must not import from any other platform module.

#### B. Data Acquisition & Storage (`src/Data/`)
*   **Responsibility:** Connects to WebSocket/REST streams or database storage layers to acquire, ingest, normalize, and cache ticking market values and candles.
*   **Key Interface:** `IMarketDataPipeline`, `IMarketDataStorage`, `IInstrumentRegistry`.
*   **Dependencies:** `src/Core/` only.

#### C. Research Intelligence (`src/Research/`)
*   **Responsibility:** Distributes quantitative, fundamental, and sentiment (NLP) operations into isolated research agents that analyze trends and output independent macro/micro insights.
*   **Key Interfaces:** `IResearchAgent`, `INaturalLanguageAgent`, `IQuantitativeAgent`, `IResearchCoordinator`.
*   **Dependencies:** `src/Core/`.

#### D. Strategy Intelligence (`src/Strategy/`)
*   **Responsibility:** Formulates dynamic market signal projections and builds target portfolio weights using optimized allocation rules (e.g., Black-Litterman, Mean-Variance models). Monitors regime state shifts.
*   **Key Interfaces:** `IPortfolioOptimizer`, `IRegimeClassifier`, `IMultiTimeframeStrategy`.
*   **Dependencies:** `src/Core/` and `src/Strategy/` (uses research insights as input).

#### E. Risk Intelligence (`src/Risk/`)
*   **Responsibility:** Zero-trust system gatekeeper. Reviews proposed portfolio target weights against real-time capital constraints, Value at Risk (VaR), portfolio drawdown limits, and sector concentration boundaries.
*   **Key Interfaces:** `IRiskPolicy`, `IVolatilityModel`, `IPowerArbiter`.
*   **Dependencies:** `src/Core/`.

#### F. Decision Intelligence (`src/Decision/`)
*   **Responsibility:** Synthesizes final execution decisions. Resolves position rebalancing allocations against current holdings, monitors state transitions using a formal state-machine, and activates emergency halts (circuit breakers).
*   **Key Interfaces:** `IDecisionStateMachine`, `IEmergencyCircuitBreaker`, `IConsensusArbiter`.
*   **Dependencies:** `src/Core/`.

#### G. Trading Execution (`src/Execution/`)
*   **Responsibility:** Connects with physical exchange APIs (CEXs/DEXs). Applies Smart Order Routing (SOR) protocols to split large blocks and capture liquidity while tracking execution latency.
*   **Key Interfaces:** `IVenueClient`, `ISmartOrderRouter`, `ILatencyTracker`.
*   **Dependencies:** `src/Core/`.

#### H. Learning & Evolution (`src/Learning/`)
*   **Responsibility:** Monitors real-time trading metrics and slippage to generate feedback rewards. Updates model parameters, triggers offline retraining, and runs Bayesian tuning passes.
*   **Key Interfaces:** `IPerformanceMetricsCalculator`, `IFeatureStore`, `IHyperparameterTuner`.
*   **Dependencies:** `src/Core/`.

#### I. Infrastructure (`src/Infrastructure/`)
*   **Responsibility:** Handles system-wide cross-cutting concerns: logger routing (JSON/console streams), configuration mapping, database client factories, and secret handling.
*   **Key Files:**
    *   `config.py`: Environment variable extraction and platform limits.
    *   `logging.py`: Structured JSON logging for Grafana or cloud log routers.
*   **Dependencies:** External packages (logging, os, json, etc.).

---

### 2. Component Data Flow
The platform enforces a strict unidirectional data flow to prevent race conditions and maintain determinism.

```
                  ┌───────────────────────┐
                  │  Market Ingress (A)   │
                  └───────────┬───────────┘
                              │ Tick / Bar
                              ▼
                  ┌───────────────────────┐
                  │ Research Agents (P)   │
                  └───────────┬───────────┘
                              │ Research Insights
                              ▼
                  ┌───────────────────────┐
                  │ Strategy Engines (E)  │
                  └───────────┬───────────┘
                              │ Target Weights
                              ▼
                  ┌───────────────────────┐
                  │  Risk Evaluators (E)  │
                  └───────────┬───────────┘
                              │ Risk-Adjusted Allocation
                              ▼
                  ┌───────────────────────┐
                  │ Decision Consensus (S)│
                  └───────────┬───────────┘
                              │ Execution Directives
                              ▼
                  ┌───────────────────────┐
                  │ Execution Venues (FIN)│
                  └───────────┬───────────┘
                              │ Fill Results & Latency
                              ▼
                  ┌───────────────────────┐
                  │ Learning Loops (FIN)  │
                  └───────────────────────┘
```

1.  **Ingress:** Ingestion pipeline updates real-time buffers and triggers the `IResearchCoordinator`.
2.  **Synthesis:** Quantitative and NLP agents process raw data into `ResearchReport` packages.
3.  **Alpha Posture:** Strategy engines convert the `ResearchReport` into target portfolio allocations (`StrategyInsight`).
4.  **Sizing Constraints:** Risk policy filters scale allocations down or block assets, yielding a signed `RiskAssessment`.
5.  **State Reconciler:** Decision state-machine evaluates current positions and issues concrete rebalance orders (`PortfolioDecision`).
6.  **Route Execution:** Smart Order Router (SOR) routes portions to specific exchanges via `IVenueClient`.
7.  **Telemetry Review:** Execution results are serialized into `LearningFeedback` to update feature stores and tune system models.

---

### 3. Dependency DAG (Directed Acyclic Graph)
The architectural design ensures that dependencies form a strict Directed Acyclic Graph (DAG) preventing circular dependencies:

```
           [ Infrastructure ]
                   │
                   ▼
               [ Core ] <──────────────┐
              ▲   ▲    ▲               │
             ╱    │     ╲              │
     [ Data ] [ Risk ] [ Execution ]   │ (Imports contracts & models)
       ▲                    ▲          │
       │                    │          │
   [ Research ] ───────► [ Decision ]  │
       │                    ▲          │
       ▼                    │          │
   [ Strategy ] ────────────┘          │
       │                               │
       ▼                               │
   [ Learning ] ───────────────────────┘
```

*   **Core** is completely leaf-level (imports no other platform folders).
*   **Data**, **Risk**, and **Execution** depend only on **Core** abstractions and **Infrastructure** utilities.
*   **Research** pulls from **Data** values and targets **Core** models.
*   **Strategy** consumes **Research** outputs.
*   **Decision** imports **Risk** assessments and **Strategy** signals to arbitrate execution tasks.
*   **Learning** wraps the end of the pipeline, reading **Execution** results to adapt variables.
