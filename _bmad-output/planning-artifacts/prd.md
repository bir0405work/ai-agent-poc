---
stepsCompleted: ['step-01-init', 'step-02-discovery', 'step-02b-vision', 'step-02c-executive-summary', 'step-03-success', 'step-04-journeys', 'step-05-domain', 'step-06-innovation', 'step-07-project-type', 'step-08-scoping', 'step-09-functional', 'step-10-nonfunctional', 'step-11-polish']
inputDocuments:
  - '_bmad-output/planning-artifacts/research/technical-python-mcp-agent-research-2026-03-08.md'
workflowType: 'prd'
classification:
  projectType: 'api_backend'
  domain: 'general'
  complexity: 'medium'
  projectContext: 'greenfield'
---

# Product Requirements Document - ai-agent-poc

**Author:** vincent
**Date:** 2026-03-10

## Executive Summary

此專案旨在開發一個基於 Model Context Protocol (MCP) 標準的 Python AI Agent。部署於 Google Cloud Run 的無伺服器架構上，並由 Vertex AI Gemini 驅動，該 Agent 將作為核心 API 後端服務，解決傳統 AI 整合中工具碎片化的痛點。透過標準化介面，它能動態介接外部資料庫與服務，大幅降低開發與維護成本，同時確保企業級的安全性與擴展性。

### What Makes This Special

本產品的差異化在於「全面採用 MCP 標準」與「Cloud Run 無狀態部署」的最佳實踐結合。相較於將工具邏輯硬編碼在提示詞中的傳統做法，本 Agent 實現了推理核心與工具調用的真正解耦。這意味著未來在擴展新功能或切換底層 LLM 時，只需抽換獨立的 MCP Server 即可，為主系統提供了無與倫比的靈活性與向後相容性，是構建未來多代理人 (Multi-Agent) 生態系的基石。

## Project Classification

- **Project Type:** api_backend
- **Domain:** general
- **Complexity:** medium
- **Project Context:** greenfield

## Success Criteria

### User Success

- 開發者能於 1 小時內成功串接並啟動此 MCP Agent。
- Agent 能在無需修改核心程式碼的情況下，正確識別並調用外掛的 MCP Server 工具。

### Business Success

- 驗證並建立企業內部 AI Agent 的標準化整合打法 (Playbook)。
- 降低未來開發新 Agent 時工具整合的人力成本至少 50%。

### Technical Success

- 部署於 Cloud Run 上支援「縮容至零 (Scale-to-zero)」，冷啟動時間控制在 3 秒內。
- 透過 Pydantic AI 或類似框架，確保與外部工具溝通的型別安全及 99% 的工具調用成功率。

### Measurable Outcomes

- 完成 1 個端到端的 PoC 實作 (包含至少 1 個 MCP Server 的互動)。
- 部署成功率與健康度檢查 100% 通過。

## Product Scope

### MVP - Minimum Viable Product

- 建立基於 Python 的 MCP Client 基礎專案結構。
- 整合 Vertex AI Gemini 1.5 Flash 作為預設推理模型。
- 實作與本機或遠端單一 MCP Server 的連線與工具調用。
- 容器化並提供 Cloud Run 部署腳本。

### Growth Features (Post-MVP)

- 導入 Firestore 進行對話歷史 (Session Memory) 的持久化儲存。
- 實作 LLM-as-a-Judge 自動化測試與評估機制。
- 支援同時連接多個不同來源的 MCP Servers。

### Vision (Future)

- 演進為支援多代理人 (Multi-Agent) 協作的中央協調節點。
- 完全與企業內部所有 SaaS 工具與知識庫透過 MCP 無縫整合，成為企業級智慧大腦。

## User Journeys

### 1. Backend Engineer (開發與整合測試)

**情境：** 開發者想要驗證 MCP Agent 是否能正確呼叫本地或遠端的工具。
**旅程：**

- 下載專案後，開發者在 `.env` 中設定 `GEMINI_API_KEY` 與 MCP Server 的連線資訊。
- 啟動本地 `uvicorn` 伺服器，並透過 Postman 呼叫 `/chat` API，詢問「今天台北天氣如何？」。
- Pydantic AI Agent 接收到請求後，自動識別需要調用天氣 MCP Server 的工具，取得資料後再由 Gemini 模型彙整回答。
- 開發者迅速看到完整、格式化後的回應，確認核心架構運作正常。

### 2. DevOps Engineer (雲端部署與維運)

**情境：** 維運人員需要將經過驗證的 PoC 部署到生產/Staging 環境並確認系統穩定度。
**旅程：**

- 執行 `gcloud run deploy` 觸發部署，Cloud Build 自動讀取 Dockerfile 完成建置並部署至 Cloud Run。
- 部署完成後，維運人員透過呼叫 `/health` 檢查端點，確認服務已就緒。
- 在沒有請求的狀態下，Cloud Run 實例縮容至 0；當有新請求湧入時，透過預配置能於 3 秒內冷啟動。
- 透過 Cloud Logging，維運人能清楚看到每次 LLM 呼叫的 Token 消耗、延遲以及 MCP 通訊紀錄。

### Journey Requirements Summary

- **核心 API：** 必需實作 `/chat` (對話介面) 與 `/health` (健康度檢查)。
- **環境變數管理：** 需能靈活設定各種金鑰、MCP Server URIs 等參數。
- **日誌追蹤：** 需輸出結構化日誌以便 Cloud Logging 收集 Token 消費與錯誤訊息。
- **容器化支援：** 提供輕量化且最佳化的 Dockerfile 以降低 Cloud Run 冷啟動時間。

## api_backend Specific Requirements

### Project-Type Overview

本專案為一個無狀態的 API 後端服務，主要處理來自使用者的自然語言對話請求，並動態調用 MCP 協定的外部工具來回覆。建構於 FastAPI 與 Pydantic AI 之上。

### Technical Architecture Considerations

- 採用 Stateless 架構以符合 Cloud Run 的特性。
- 所有與 MCP Server 的連線以 JSON-RPC over HTTP (或 Stdout/Stdin 若為本地工具) 進行。

### API Endpoint Specifications

- `POST /chat`: 接收使用者的對話訊息字串，回傳 Agent 推理與調用工具後的最終字串回應。
- `GET /health`: 用於 Cloud Run 的 Liveness 與 Readiness 探針，回傳 `{ "status": "ok" }`。

### Authentication Model

- 對外 API 暫不設置複雜的 Auth，但針對 Server-to-Server 溝通，未來將依賴 Google Cloud IAM (Service Account 權限)。
- 第三方 API 金鑰 (如 `GEMINI_API_KEY`) 與 MCP Server 金鑰將透過 Google Secret Manager 或環境變數 (`.env`) 安全載入。

### Data Schemas & Formats

- 請求與回應格式皆為標準 JSON。
- 工具描述 (Tools Schema) 將嚴格遵循 JSON Schema 格式供 Gemini 判讀。

### Error Codes & Diagnostics

- **200 OK**: 成功處理請求。
- **400 Bad Request**: 格式錯誤。
- **500 Internal Server Error**: MCP Server 連線失敗或 LLM API 呼叫失敗。

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Problem-solving MVP (旨在快速驗證 Python MCP Client 能成功整合外部工具與 Gemini，並穩定運行於 Cloud Run)。
**Resource Requirements:** 1 Backend Engineer (兼 DevOps)。

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**

- Backend Engineer 開發與整合測試 (本地開發與連線驗證)。
- DevOps Engineer 雲端部署與維運 (Cloud Run 部署與日誌查看)。

**Must-Have Capabilities:**

- FastAPI 伺服器與 Pydantic AI Agent 核心框架。
- Gemini 1.5 Flash 整合。
- 單一 MCP Server (本地/遠端) 的溝通防呆機制。

### Risk Mitigation Strategy

**Technical Risks:** MCP 協定實作與型別安全。
*Mitigation:* 使用已支援 MCP 的 `pydantic-ai` 與 `fastmcp` 框架，減少從頭刻劃的錯誤。
**Market Risks:** 開發者對此標準的接受度與實用性。
*Mitigation:* 開源並提供清楚的文件與快速啟動範例 (`docker-compose` 或快速指令)。
**Resource Risks:** API 呼叫成本過高。
*Mitigation:* 設定 Vertex AI 的 Budget Alert，並限制 Prompts Tokens 數量。

## Functional Requirements

### Agent Operations

- FR1: 系統可以接收並解析使用者的自然語言對話請求字串。
- FR2: 系統可以自動識別並透過型別驗證決定需要呼叫哪個 MCP Server 上的工具。
- FR3: 系統可以向遠端或本地的 MCP Server 寄送 JSON-RPC 工具調用請求並取得執行結果。
- FR4: 系統可以使用 Vertex AI Gemini 1.5 Flash 模型根據工具結果生成最終的自然語言回覆。

### System Configuration & Management

- FR5: 管理員可以透過設定純文字環境變數 (`.env` 或 Secret Manager) 提供 `GEMINI_API_KEY` 與 MCP Server URL 等連線參數。
- FR6: 系統可以於啟動時自行載入所有設定參數，無需重新編譯程式碼。
- FR7: 系統可以提供一個無附帶驗證的 GET 端點供監控系統確認其健康狀態。

### Observability & Logging

- FR7: 系統可以提供一個無附帶驗證的 GET 端點供監控系統確認其健康狀態。

### Observability & Logging

- FR8: 系統可以紀錄每一筆傳入請求的 Request ID、花費時間 (Latency) 與基本狀態碼。
- FR9: 當 MCP 通訊失敗或 LLM 產生錯誤時，系統可以記錄異常堆疊 (Stack Trace) 並回傳適當的使用者錯誤訊息。

## Non-Functional Requirements

### Performance & Scalability

- Cloud Run 冷啟動 (Cold Start) 時間必須低於 3 秒。
- 熱啟動 (Warm Start) 情境下，系統在不計算外部 LLM 推理時間的狀況下，請求處理延遲 (Overhead) 應確保低於 500ms。
- 系統應能穩定支援 Cloud Run 的自動水平擴展 (Auto-scaling)，處理突發性的大量對話請求而不遺失資料。

### Security

- 所有的 API Key (包含 `GEMINI_API_KEY`) 以及第三方存取權杖絕對不可硬編碼 (Hardcode) 於原始碼中，必須透過環境變數或 Google Cloud Secret Manager 注入。
- 部署於 Cloud Run 的 Service Account 應遵循最小權限原則 (Least Privilege)，僅賦予 Vertex AI User 與 Secret Manager Secret Accessor 等必要權限。

### Integration

- 與外部工具的溝通必須 100% 遵守標準的 Model Context Protocol (MCP) JSON-RPC 格式，確保未來能隨插即用任何符合標準的 MCP Server。
