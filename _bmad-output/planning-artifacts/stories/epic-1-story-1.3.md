# Epic 1: AI Agent 核心對話能力 (Core Agent Conversation)
開發者或終端用戶可成功發送自然語言訊息，獲得 Gemini 模型回覆；並可透過環境變數管理配置與檢查系統健康度。此 Epic 將建立 FastAPI 專案骨架與基本 Pydantic AI 實作。
**FRs covered:** FR1, FR4, FR5, FR6, FR7
---

## Story 1.3: 基礎 AI Agent 對話端點實作

As a 終端用戶,
I want 能夠透過 API 傳送自然語言字串並獲得 AI 產生的回覆,
So that 我能與基礎系統進行基本對話對接。

**Acceptance Criteria:**

- **Given** 系統已設定合法的 `GEMINI_API_KEY` 並執行中
- **When** 使用者傳送字串至 `POST /chat`
- **Then** 回傳的 JSON 包含 Gemini AI 最終的自然語言回覆，且無程式崩潰發生
