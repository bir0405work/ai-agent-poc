---
stepsCompleted: ['step-01-validate-prerequisites', 'step-02-design-epics', 'step-03-create-stories', 'step-04-final-validation']
inputDocuments:
  - '_bmad-output/planning-artifacts/prd.md'
  - '_bmad-output/planning-artifacts/architecture.md'
---

# ai-agent-poc - Epic Breakdown

## Overview

This document provides the complete epic and story breakdown for ai-agent-poc, decomposing the requirements from the PRD, UX Design if it exists, and Architecture requirements into implementable stories.

## Requirements Inventory

### Functional Requirements

- FR1: 系統可以接收並解析使用者的自然語言對話請求字串。
- FR2: 系統可以自動識別並透過型別驗證決定需要呼叫哪個 MCP Server 上的工具。
- FR3: 系統可以向遠端或本地的 MCP Server 寄送 JSON-RPC 工具調用請求並取得執行結果。
- FR4: 系統可以使用 Vertex AI Gemini 1.5 Flash 模型根據工具結果生成最終的自然語言回覆。
- FR5: 管理員可以透過設定純文字環境變數 (`.env` 或 Secret Manager) 提供 `GEMINI_API_KEY` 與 MCP Server URL 等連線參數。
- FR6: 系統可以於啟動時自行載入所有設定參數，無需重新編譯程式碼。
- FR7: 系統可以提供一個無附帶驗證的 GET 端點供監控系統確認其健康狀態。
- FR8: 系統可以紀錄每一筆傳入請求的 Request ID、花費時間 (Latency) 與基本狀態碼。
- FR9: 當 MCP 通訊失敗或 LLM 產生錯誤時，系統可以記錄異常堆疊 (Stack Trace) 並回傳適當的使用者錯誤訊息。

### NonFunctional Requirements

- NFR1: Cloud Run 冷啟動 (Cold Start) 時間必須低於 3 秒。
- NFR2: 熱啟動 (Warm Start) 情境下，系統在不計算外部 LLM 推理時間的狀況下，請求處理延遲 (Overhead) 應確保低於 500ms。
- NFR3: 系統應能穩定支援 Cloud Run 的自動水平擴展 (Auto-scaling)，處理突發性的大量對話請求而不遺失資料。
- NFR4: 所有的 API Key (包含 `GEMINI_API_KEY`) 以及第三方存取權杖絕對不可硬編碼 (Hardcode) 於原始碼中，必須透過環境變數或 Google Cloud Secret Manager 注入。
- NFR5: 部署於 Cloud Run 的 Service Account 應遵循最小權限原則 (Least Privilege)，僅賦予 Vertex AI User 與 Secret Manager Secret Accessor 等必要權限。
- NFR6: 與外部工具的溝通必須 100% 遵守標準的 Model Context Protocol (MCP) JSON-RPC 格式，確保未來能隨插即用任何符合標準的 MCP Server。

### Additional Requirements

- [Architecture Requirement] Starter Template: 初始化專案應使用 `uv init ai-agent-poc && cd ai-agent-poc && uv add fastapi "uvicorn[standard]" pydantic-ai google-genai mcp` (影響 Epic 1 Story 1)
- [Architecture Requirement] 狀態持久化 (State & Memory Persistence) 需整合 Cloud Firestore
- [Architecture Requirement] Secrets Management 需使用 `pydantic-settings` 並整合 Google Cloud Secret Manager (Production環境)
- [Architecture Requirement] 基礎建設監控需實作 OpenTelemetry (`opentelemetry-sdk`)
- [Architecture Requirement] 必須確保 JSON 序列化過程中，Python `snake_case` 將自動轉換為 JSON API 的 `camelCase` (`alias_generator = to_camel`)

### FR Coverage Map

FR1: Epic 1 - 系統可以接收並解析使用者的自然語言對話請求字串。
FR2: Epic 2 - 系統可以自動識別並透過型別驗證決定需要呼叫哪個 MCP Server 上的工具。
FR3: Epic 2 - 系統可以向遠端或本地的 MCP Server 寄送 JSON-RPC 工具調用請求並取得執行結果。
FR4: Epic 1 - 系統可以使用 Vertex AI Gemini 1.5 Flash 模型根據工具結果生成最終的自然語言回覆。
FR5: Epic 1 - 管理員可以透過設定純文字環境變數 (`.env` 或 Secret Manager) 提供連線參數。
FR6: Epic 1 - 系統可以於啟動時自行載入所有設定參數，無需重新編譯程式碼。
FR7: Epic 1 - 系統可以提供一個無附帶驗證的 GET 端點供監控系統確認其健康狀態。
FR8: Epic 3 - 系統可以紀錄每一筆傳入請求的 Request ID、花費時間 (Latency) 與基本狀態碼。
FR9: Epic 2 - 當 MCP 通訊失敗或 LLM 產生錯誤時，系統可以記錄異常堆疊 (Stack Trace) 並回傳適當的使用者錯誤訊息。

## Epic List

### Epic 1: AI Agent 核心對話能力 (Core Agent Conversation)

開發者或終端用戶可成功發送自然語言訊息，獲得 Gemini 模型回覆；並可透過環境變數管理配置與檢查系統健康度。此 Epic 將建立 FastAPI 專案骨架與基本 Pydantic AI 實作。
**FRs covered:** FR1, FR4, FR5, FR6, FR7

### Story 1.1: FastAPI 專案骨架建立與健康度檢查

As a 開發者,
I want 透過 uv 初始化專案並具備一個 `/health` 端點,
So that 我可以成功部署無狀態服務且讓監控系統確認其運行狀態。

**Acceptance Criteria:**

**Given** 一個乾淨的開發環境
**When** 執行 `uv init` 與加入所需套件並啟動伺服器
**Then** 可以成功呼叫 `GET /health` 端點
**And** 回傳 HTTP 200 與 `{"status": "ok"}` 的 JSON 結構

### Story 1.2: 環境變數設定與驗證載入

As a 管理員,
I want 系統於啟動時能透過 pydantic-settings 載入 `.env` 或 Secret Manager 中的變數,
So that 諸如 `GEMINI_API_KEY` 等敏感資訊不會被硬編碼於系統碼中。

**Acceptance Criteria:**

**Given** 在 `.env` 中設定了合法的 `GEMINI_API_KEY`
**When** FastAPI 應用程式啟動時
**Then** 系統能成功解析設定值且不報錯
**And** 若未提供必要的環境變數，系統應於啟動階段報錯停止

### Story 1.3: 基礎 AI Agent 對話端點實作

As a 終端用戶,
I want 能夠透過 API 傳送自然語言字串並獲得 AI 產生的回覆,
So that 我能與基礎系統進行基本對話對接。

**Acceptance Criteria:**

**Given** 系統已設定合法的 `GEMINI_API_KEY` 並執行中
**When** 使用者傳送字串至 `POST /chat`
**Then** 回傳的 JSON 包含 Gemini AI 最終的自然語言回覆，且無程式崩潰發生

### Epic 2: MCP 工具動態調用與整合 (MCP Tool Integration)

Agent 能根據對話情境，自動識別並透過 JSON-RPC 呼叫外部 MCP Server 的工具取得資料後回覆；且能處理通訊失敗並給予友善錯誤提示。
**FRs covered:** FR2, FR3, FR9

### Story 2.1: 實作 MCP JSON-RPC Client 連線層

As a 開發者,
I want 系統提供一個 MCP Connector 模組負責 JSON-RPC 通訊,
So that 我能建立並管理與本地層或遠端 MCP Server 的請求傳送與回應處理。

**Acceptance Criteria:**

**Given** 合法的遠端 MCP Server URL
**When** 傳送包含合法參數的工具呼叫 Payload
**Then** 能夠成功取得遠端伺服器回傳的 `CallToolResult` JSON 資料
**And** 系統能在超時 (Timeout) 或連線失敗時拋出專用例外

### Story 2.2: 將 MCP 工具註冊給 Pydantic AI Agent

As a 終端用戶,
I want 傳送的對話請求若需要外部查詢，AI Agent 可以自動去呼叫 MCP 工具,
So that 我能獲得結合了即時外部資訊的回答。

**Acceptance Criteria:**

**Given** MCP Connector 運作正常
**When** 使用者發送「幫我查詢目前台北天氣」的請求至 `/chat` 端點
**Then** Pydantic AI 會透過型別驗證觸發相對應的 `weather_mcp` 工具
**And** 最終回覆是基於該工具回傳結果所生成的自然語言

### Story 2.3: 統一的錯誤攔截與 API 例外回傳

As a 前端開發人員/終端客戶端,
I want 當底層 MCP 呼叫錯誤或 LLM 例外時能收到統一格式的 HTTP 回應,
So that 我能明確顯示錯誤資訊而不會收到原生 500 html。

**Acceptance Criteria:**

**Given** MCP Server 不在線或回傳不合法格式
**When** 觸發工具呼叫
**Then** 系統能攔截錯誤並記錄 Stack Trace 於 Log
**And** `POST /chat` 端點回傳 500 HTTP 狀態碼與標準化 JSON 錯誤訊息：`{"detail": {"code": "MCP_ERROR", "message": "..."}}`

### Epic 3: 系統可觀測性與對話記憶 (Observability & State Persistence)

維運人員可完整追蹤每筆請求的 Latency 與狀態（包含 Token）；系統具備雲端持久化能力，讓未來的對話保留上下文。
**FRs covered:** FR8

### Story 3.1: Firestore Session 記憶機制實作

As a 終端用戶,
I want 我的每一次對話紀錄都能被儲存起來,
So that 當我發送後續對話時，系統能記得我剛剛講過的話。

**Acceptance Criteria:**

**Given** 使用者帶有一個特定的 session_id 呼叫 `/chat`
**When** Pydantic AI 完成一輪對話生成
**Then** 該對話陣列會被序列化 (JSON) 並寫入至 Cloud Firestore
**And** 下次同一個 session_id 呼叫時，系統能先從 Firestore 拉回先前的歷史對話

### Story 3.2: 整合 OpenTelemetry 與 Logging 追蹤

As a 維運人員,
I want 系統的每個請求都能輸出標準化的 Trace 與 Log,
So that 當有延遲或錯誤發生時，我能透過 Cloud Logging 快速除錯。

**Acceptance Criteria:**

**Given** 系統運行在 Cloud Run
**When** 一個請求流入 FastAPI
**Then** OpenTelemetry 中介軟體會生成唯一的 Request ID 與 Trace ID
**And** 包含 MCP 呼叫在內的子操作都會被紀錄耗時 (Latency) 輸出成結構化日誌 (JSON)
