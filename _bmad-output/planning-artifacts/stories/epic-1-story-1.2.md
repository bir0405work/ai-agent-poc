# Epic 1: AI Agent 核心對話能力 (Core Agent Conversation)
開發者或終端用戶可成功發送自然語言訊息，獲得 Gemini 模型回覆；並可透過環境變數管理配置與檢查系統健康度。此 Epic 將建立 FastAPI 專案骨架與基本 Pydantic AI 實作。
**FRs covered:** FR1, FR4, FR5, FR6, FR7
---

## Story 1.2: 環境變數設定與驗證載入

As a 管理員,
I want 系統於啟動時能透過 pydantic-settings 載入 `.env` 或 Secret Manager 中的變數,
So that 諸如 `GEMINI_API_KEY` 等敏感資訊不會被硬編碼於系統碼中。

**Acceptance Criteria:**

- **Given** 在 `.env` 中設定了合法的 `GEMINI_API_KEY`
- **When** FastAPI 應用程式啟動時
- **Then** 系統能成功解析設定值且不報錯
- **And** 若未提供必要的環境變數，系統應於啟動階段報錯停止
