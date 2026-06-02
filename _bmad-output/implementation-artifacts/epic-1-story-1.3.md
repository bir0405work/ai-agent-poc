# Story 1.3: 基礎 AI Agent 對話端點實作

Status: review

## Story

As a 終端用戶,
I want 能夠透過 API 傳送自然語言字串並獲得 AI 產生的回覆,
so that 我能與基礎系統進行基本對話對接。

## Acceptance Criteria

1. **Given** 系統已設定合法的 `GEMINI_API_KEY` 並執行中
   **When** 使用者傳送字串至 `POST /chat`
   **Then** 回傳的 JSON 包含 Gemini AI 最終的自然語言回覆，且無程式崩潰發生
2. **Given** 發送請求至 `POST /chat`
   **When** Pydantic 自動處理 JSON 序列化時
   **Then** 回傳的 JSON 格式必須使用 `camelCase` (透過 `alias_generator = to_camel`)

## Tasks / Subtasks

- [x] Task 1: 建立 Pydantic AI Agent 模組 (AC: 1)
  - [x] 實作 `src/agent/core.py`，定義連接 Gemini 1.5 Flash 的基本 Agent 實例。
  - [x] 實作 `src/agent/models.py` 定義與 Agent 互動的相關 Request/Response 模型 (需設定 `alias_generator = to_camel`)。
- [x] Task 2: 實作 FastAPI `POST /chat` 端點 (AC: 1, 2)
  - [x] 於 `src/api/routers/chat.py` 建立 `POST /chat` 路由。
  - [x] 接收使用者自然語言輸入，並呼叫 `agent.core` 取得回覆。
  - [x] 處理底層 LLM 呼叫可能的例外，並轉換成標準化 500 error 格式。
- [x] Task 3: 撰寫測試驗證對話端點 (AC: 1, 2)
  - [x] 撰寫單元測試驗證 Agent 模型資料格式 (`camelCase` 輸出)。
  - [x] 撰寫整合測試 (Mocking Gemini API) 驗證 `POST /chat` 請求流程。

## Dev Notes

- **Technical Stack**: Python 3.12+, FastAPI, Pydantic AI, google-genai.
- **Architecture Compliance**:
  - API Boundary: API 層 (`src/api/routers/chat.py`) 僅負責接收請求與回傳標準格式，不應包含 Agent 推理的細節邏輯。
  - Agent Dependency: 呼叫 Vertex AI Gemini 1.5 Flash 模型，需確保設定檔已由 `src/config/settings.py` 載入正確的 Key (參照 Story 1.2)。
  - Naming Conventions: 檔案與變數使用 `snake_case`，類別使用 `PascalCase`，JSON 輸入輸出統一轉換為 `camelCase`。
  - Error Handling 規範: 任何 LLM 錯誤拋出需以 `HTTPException` 並包含預期結構 `{"detail": {"code": "LLM_ERROR", "message": "..."}}`。
- **Testing Requirements**:
  - 需要針對 Agent 的對話功能撰寫 Mock 測試，確保不消耗真實 API Quota 的情況下 CI 能順利通過。
  - 驗證 Pydantic Model 的 alias_generator 設定是否正確轉換變數名稱。

### Project Structure Notes

- `src/api/routers/chat.py`: 新增 Chat 端點路由。
- `src/agent/core.py`: 新增 Pydantic AI Agent 定義。
- `src/agent/models.py`: 定義 ChatRequest 與 ChatResponse Pydantic Models。
- `tests/unit/test_agent.py`: 新增 Agent 邏輯測試。
- `tests/integration/test_chat_api.py`: 新增 API 端點整合測試。

### References

- [PRD - Functional Requirements FR1, FR4](file:///Users/awawa/worksapace/antigravity/ai-agent-poc/_bmad-output/planning-artifacts/prd.md)
- [Architecture - Implementation Patterns](file:///Users/awawa/worksapace/antigravity/ai-agent-poc/_bmad-output/planning-artifacts/architecture.md)

## Dev Agent Record

### Agent Model Used

Gemini 2.5 Pro (BMad Developer)

### Debug Log References

### Completion Notes List

- 實作了使用 Pydantic AI + Gemini 1.5 Flash 的 core Agent
- 增加了 models 定義，實作 `alias_generator=to_camel` 以符合 JSON API 慣例
- 在 `main.py` 註冊了 `chat_router` 端點，處理例外並統包成 500 "LLM_ERROR"
- 補充完整單元測試及應用程式 API 整合測試 (使用了 `unittest.mock`)

### File List

- `src/agent/models.py` (新增)
- `src/agent/core.py` (新增)
- `src/api/routers/chat.py` (新增)
- `src/main.py` (修改)
- `tests/unit/test_agent.py` (新增)
- `tests/integration/test_chat_api.py` (新增)
