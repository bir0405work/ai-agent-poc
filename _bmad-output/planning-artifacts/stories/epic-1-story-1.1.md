# Epic 1: AI Agent 核心對話能力 (Core Agent Conversation)
開發者或終端用戶可成功發送自然語言訊息，獲得 Gemini 模型回覆；並可透過環境變數管理配置與檢查系統健康度。此 Epic 將建立 FastAPI 專案骨架與基本 Pydantic AI 實作。
**FRs covered:** FR1, FR4, FR5, FR6, FR7
---

## Story 1.1: FastAPI 專案骨架建立與健康度檢查

As a 開發者,
I want 透過 uv 初始化專案並具備一個 `/health` 端點,
So that 我可以成功部署無狀態服務且讓監控系統確認其運行狀態。

**Acceptance Criteria:**

- **Given** 一個乾淨的開發環境
- **When** 執行 `uv init` 與加入所需套件並啟動伺服器
- **Then** 可以成功呼叫 `GET /health` 端點
- **And** 回傳 HTTP 200 與 `{"status": "ok"}` 的 JSON 結構
