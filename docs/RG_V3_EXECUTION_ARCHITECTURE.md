# RG_V3 Execution Layer Specifications

---

### 1. Execution Layer Scope
The **Execution Layer** translates signed decision outputs into real-time orders, managing lifecycles and adapting broker messages.

---

### 2. Abstractions
*   **IExecutionProvider:** Evaluates target balances and places orders.
*   **IOrderManager:** Tracks states and audit trails.
*   **IBrokerAdapter:** Concrete adapter to exchanges (e.g., MetaTrader5 or generic exchanges).
