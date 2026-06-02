# Epic 2: MCP 工具動態調用與整合 (MCP Tool Integration)
Agent 能根據對話情境，自動識別並透過 JSON-RPC 呼叫外部 MCP Server 的工具取得資料後回覆；且能處理通訊失敗並給予友善錯誤提示。
**FRs covered:** FR2, FR3, FR9
---

## Story 2.1: 實作 MCP JSON-RPC Client 連線層

As a 開發者,
I want 系統提供一個 MCP Connector 模組負責 JSON-RPC 通訊,
So that 我能建立並管理與本地層或遠端 MCP Server 的請求傳送與回應處理。

**Acceptance Criteria:**

- **Given** 合法的遠端 MCP Server URL
- **When** 傳送包含合法參數的工具呼叫 Payload
- **Then** 能夠成功取得遠端伺服器回傳的 `CallToolResult` JSON 資料
- **And** 系統能在超時 (Timeout) 或連線失敗時拋出專用例外
