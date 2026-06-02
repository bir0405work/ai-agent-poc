# Epic 2: MCP 工具動態調用與整合 (MCP Tool Integration)
Agent 能根據對話情境，自動識別並透過 JSON-RPC 呼叫外部 MCP Server 的工具取得資料後回覆；且能處理通訊失敗並給予友善錯誤提示。
**FRs covered:** FR2, FR3, FR9
---

## Story 2.2: 將 MCP 工具註冊給 Pydantic AI Agent

As a 終端用戶,
I want 傳送的對話請求若需要外部查詢，AI Agent 可以自動去呼叫 MCP 工具,
So that 我能獲得結合了即時外部資訊的回答。

**Acceptance Criteria:**

- **Given** MCP Connector 運作正常
- **When** 使用者發送「幫我查詢目前台北天氣」的請求至 `/chat` 端點
- **Then** Pydantic AI 會透過型別驗證觸發相對應的 `weather_mcp` 工具
- **And** 最終回覆是基於該工具回傳結果所生成的自然語言
