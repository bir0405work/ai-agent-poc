# Epic 2: MCP 工具動態調用與整合 (MCP Tool Integration)
Agent 能根據對話情境，自動識別並透過 JSON-RPC 呼叫外部 MCP Server 的工具取得資料後回覆；且能處理通訊失敗並給予友善錯誤提示。
**FRs covered:** FR2, FR3, FR9
---

## Story 2.3: 統一的錯誤攔截與 API 例外回傳

As a 前端開發人員/終端客戶端,
I want 當底層 MCP 呼叫錯誤或 LLM 例外時能收到統一格式的 HTTP 回應,
So that 我能明確顯示錯誤資訊而不會收到原生 500 html。

**Acceptance Criteria:**

- **Given** MCP Server 不在線或回傳不合法格式
- **When** 觸發工具呼叫
- **Then** 系統能攔截錯誤並記錄 Stack Trace 於 Log
- **And** `POST /chat` 端點回傳 500 HTTP 狀態碼與標準化 JSON 錯誤訊息：`{"detail": {"code": "MCP_ERROR", "message": "..."}}`
