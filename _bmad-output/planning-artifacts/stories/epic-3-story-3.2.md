# Epic 3: 系統可觀測性與對話記憶 (Observability & State Persistence)
維運人員可完整追蹤每筆請求的 Latency 與狀態（包含 Token）；系統具備雲端持久化能力，讓未來的對話保留上下文。
**FRs covered:** FR8
---

## Story 3.2: 整合 OpenTelemetry 與 Logging 追蹤

As a 維運人員,
I want 系統的每個請求都能輸出標準化的 Trace 與 Log,
So that 當有延遲或錯誤發生時，我能透過 Cloud Logging 快速除錯。

**Acceptance Criteria:**

- **Given** 系統運行在 Cloud Run
- **When** 一個請求流入 FastAPI
- **Then** OpenTelemetry 中介軟體會生成唯一的 Request ID 與 Trace ID
- **And** 包含 MCP 呼叫在內的子操作都會被紀錄耗時 (Latency) 輸出成結構化日誌 (JSON)
