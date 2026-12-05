# RG_V3 Data Engine Specification

---

### 1. Data Layer Mission
The mission of the **Data Layer** is to acquire, normalize, and validate market data feeds while providing clean, decoupled access to subsequent intelligence layers.

---

### 2. Provider Abstraction Philosophy
To prevent vendor lock-in, the system abstracts data ingestion via the `IMarketDataProvider` interface. Ingested data is normalized by the `DataNormalizer` and validated by the `DataValidator`.

Adapters:
- **MetaTrader5DataProvider:** Ingestion from MT5 terminals.
- **ExchangeDataProvider:** Ingestion from Centralized/Decentralized exchanges.
- **FileDataProvider:** Ingestion from CSV, Parquet, or JSON file dumps.

---

### 3. Historical vs Real-Time Data Architecture
*   **Historical Data:** Fetched in paginated requests and saved using `HistoricalDataService` and `IHistoricalDataRepository`.
*   **Real-Time Data:** Subscribed via `IDataStreamProvider` using reactive callback interfaces for low latency.
