---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8]
inputDocuments: ["/Users/awawa/worksapace/antigravity/ai-agent-poc/_bmad-output/planning-artifacts/prd.md", "/Users/awawa/worksapace/antigravity/ai-agent-poc/_bmad-output/planning-artifacts/research/technical-python-mcp-agent-research-2026-03-08.md"]
workflowType: 'architecture'
project_name: 'ai-agent-poc'
lastStep: 8
status: 'complete'
completedAt: '2026-03-10'
user_name: 'vincent'
date: '2026-03-10'
---
# Architecture Decision Document

_This document builds collaboratively through step-by-step discovery. Sections are appended as we work through each architectural decision together._

## Project Context Analysis

### Requirements Overview

**Functional Requirements:**
本專案核心為構建一個能接收自然語言請求的 AI Agent (FR1)。在架構設計上，重點在於實現動態的工具識別與調用機制 (FR2)，這需要與 MCP Server 進行穩定的 JSON-RPC 通訊 (FR3)。此外，Agent 需與 Vertex AI Gemini 1.5 Flash 深度整合以生成最終回覆 (FR4)。系統的設定管理必須極度靈活，需支援環境變數或 Secret Manager 的動態載入 (FR5, FR6)，並且具備完整的可觀測性，包含健康度檢查點 (FR7)、請求追蹤 (FR8) 及詳細的錯誤堆疊記錄 (FR9)。

**Non-Functional Requirements:**
效能與擴展性是決定架構的關鍵：

- **冷啟動 (Cold Start)** 必須小於 3 秒，這將嚴格限制 Docker Image 的大小與依賴套件的載入方式。
- **熱啟動 (Warm Start)** 額外延遲 (Overhead) 必須低於 500ms，需優化非同步 I/O 與通訊層。
- 必須支援 **水平自動擴展 (Scale-to-zero to infinity)**。
- 安全性方面，強制要求 **無狀態 (Stateless)** 設計與嚴格的 Secret 管理（不可 Hardcode）。
- 整合面強制 100% 遵循 **Model Context Protocol (MCP)**。

**Scale & Complexity:**
雖然定位為 MVP (Problem-solving MVP)，但在技術實作上具有一定的複雜度，特別是在無伺服器環境下實踐穩定的 MCP 通訊與完善的可觀測性。

- Primary domain: Backend API (Python, AI Agent, MCP)
- Complexity level: Medium (具有高度的整合需求與效能限制)
- Estimated architectural components: 約 4-5 個核心組件 (FastAPI Routing, Agent/LLM Engine, MCP Client Connector, Config/Secret Manager, Observability Wrapper)

### Technical Constraints & Dependencies

- **部署平台限制：** 必須部署於 Google Cloud Run，架構必須是完全無狀態的 (Stateless Request-Response)。任何 Session 狀態未來的持久化必須依賴外部服務 (如 Firestore)。
- **生態系相容性：** 強烈依賴 Python 生態系中支援 MCP 的框架 (例如：Pydantic AI)。
- **語言限制：** Python 的 GIL 可能成為 CPU 密集操作的瓶頸，需仰賴非同步 (AsyncIO / FastAPI) 架構設計來優化 I/O 密集的 LLM/MCP 呼叫。

### Cross-Cutting Concerns Identified

- **可觀測性與日誌 (Observability & Logging)：** 跨所有元件的 Request Tracking、Latency 量測與 Token 消耗監控。
- **錯誤處理與彈性 (Error Handling & Resilience)：** 對遠端 MCP Server 與 LLM API 呼叫的 Retry 機制、Timeout 設定與優雅降級 (Graceful Degradation)。
- **安全性與權限 (Security & IAM)：** 集中式的憑證管理與基於最小權限原則的 Service Account 配置。

## Starter Template Evaluation

### Primary Technology Domain

**Backend API (Python)** based on project requirements analysis (Cloud Run, FastAPI, Pydantic AI, MCP Client).

### Starter Options Considered

我評估了目前最新的 Python 生態系選項：

1. **FastAPI 標準樣板 + Pydantic AI**：提供最穩定的非同步 REST API 基礎，搭配 Pydantic AI 內建的 `MCPServerClient`，最符合我們 MVP 的無狀態 (Stateless) 與微服務需求。
2. **FastMCP Boilerplate**：雖然其 3.0 版本非常強大，具有 `fastmcp.json` 聲明式設定，但它主要是為構建 MCP Server 所設計，對於純粹作為 Client 的 Agent 來說，可能帶入不必要的依賴與複雜度。

### Selected Starter: FastAPI + Pydantic AI (Custom Foundation using `uv`)

**Rationale for Selection:**
為了確保 Cloud Run 的極速冷啟動 (< 3s) 以及對通訊流程的最高控制度，我們選擇不依賴過於龐大的黑盒子 Boilerplate。採用新一代極速 Python 套件管理器 `uv` 來初始化專案，並精準選用 FastAPI 與 Pydantic AI。這就像是為您打造一套專屬的輕量化骨架，不僅符合最佳實踐，還能省去數十個繁瑣的技術抉擇。

**Initialization Command:**

```bash
uv init ai-agent-poc && cd ai-agent-poc
uv add fastapi "uvicorn[standard]" pydantic-ai google-genai mcp
```

**Architectural Decisions Provided by Starter:**

**Language & Runtime:**
Python 3.12+，使用 `uv` 進行極速依賴管理與虛擬環境隔離。

**Styling Solution:**
N/A (此為 API 後端專案)。

**Build Tooling:**
`uv` (取代 pip/poetry，提供極快的解析與建置速度，有利於進一步優化 Cloud Build 流程)。

**Testing Framework:**
標準的 `pytest` 搭配 `pytest-asyncio` (用於測試非同步的 Agent/MCP 調用)。

**Code Organization:**
FastAPI 標準微服務結構，具備明確的關注點分離 (例如：`api/`, `agent/`, `mcp_client/`, `config/`)。

**Development Experience:**
透過 `uvicorn` 提供熱重載 (Hot-reloading) 與內建的 OpenAPI (Swagger UI) 文件，方便快速測試 `/chat` 端點，並享有 Pydantic AI 帶來的完美型別安全 (Type safety)。

**Note:** Project initialization using this command should be the first implementation story.

## Core Architectural Decisions

### Decision Priority Analysis

**Critical Decisions (Block Implementation):**

- Starter Template Options (FastAPI + Pydantic AI selected)
- Data/State Persistence Strategy (Cloud Firestore selected)
- Configuration & Secrets Management (Cloud Secret Manager selected)

**Important Decisions (Shape Architecture):**

- Observability and Logging Strategy (OpenTelemetry selected)

**Deferred Decisions (Post-MVP):**

- Vector Database for RAG (deferred until long-term memory or document search is explicitly required)
- Authentication for external integrations (deferred until MVP validates core MCP functionality)

### Data Architecture

**State & Memory Persistence: Cloud Firestore**

- **Rationale:** Cloud Run is completely stateless. To maintain conversation history (Session Memory) efficiently, Firestore offers native JSON storage that perfectly aligns with Pydantic AI's message format. It acts as a serverless NoSQL database, scaling automatically to zero or handling huge loads without manual provisioning.
- **Provided by Starter:** No, requires explicit integration (`google-cloud-firestore`).

### Authentication & Security

**Configuration & Secret Management: `.env` (Local) + Google Cloud Secret Manager (Production)**

- **Rationale:** Standardizing configuration through `pydantic-settings` to seamlessly switch between local `.env` files for rapid development and Google Cloud Secret Manager for production and staging. This ensures API keys (like `GEMINI_API_KEY`) and MCP configurations are securely handled under IAM least privilege, avoiding any hardcoding.
- **Provided by Starter:** Partly, Pydantic provides the structure, but Secret Manager integration is custom.

### Infrastructure & Deployment (Observability)

**Observability Implementation: OpenTelemetry**

- **Rationale:** To fulfill the non-functional requirements of tracking LLM Token consumption, MCP latency, and error tracing in a distributed (API + External MCP Servers) environment. OpenTelemetry provides a vendor-neutral standard for traces and logs that natively exports to Google Cloud operations or other APM tools, and is increasingly supported by the Python AI ecosystem.
- **Provided by Starter:** No, requires explicit middleware/tracing setup (`opentelemetry-sdk`, etc.).

### Decision Impact Analysis

**Implementation Sequence:**

1. Initialize the project repository (`uv init ...`)
2. Implement Configuration load logic (`pydantic-settings` mapping `.env` and Secret Manager abstraction)
3. Set up the core FastAPI application and basic routing (`/chat`, `/health`)
4. Implement the Pydantic AI Agent connecting to Gemini
5. Implement the MCP Client logic to dynamically call external tools
6. Integrate Firestore for conversation persistence
7. Wrap with OpenTelemetry for tracing and logging
8. Dockerize and configure Cloud Build / Cloud Run manifestations

**Cross-Component Dependencies:**

- The Pydantic AI Agent relies heavily on the Configuration component for keys and MCP URL endpoints.
- Observability (OpenTelemetry) must be implemented early enough to wrap both the LLM API calls and the outgoing MCP JSON-RPC requests to provide accurate debugging.

## Implementation Patterns & Consistency Rules

### Pattern Categories Defined

**Critical Conflict Points Identified:**
3 areas where AI agents could make different choices (Naming, Data Formats, Error Handling).

### Naming Patterns

**Code & API Naming Conventions:**

- **檔案命名 (File Naming):** 統一使用 `snake_case` (例如：`mcp_client.py`, `agent_service.py`)。
- **類別與模型 (Classes & Models):** 統一使用 `PascalCase` (例如：`ChatRequest`, `McpToolSchema`)。
- **變數與函式 (Variables & Functions):** 統一使用 `snake_case` (例如：`get_user_session()`, `gemini_api_key`)。
- **API 端點 (API Endpoints):** 統一使用小寫與連字號，不加結尾斜線 (例如：`/api/v1/chat-sessions`)。

### Format Patterns

**Data Exchange Formats:**

- **API 請求與回應 (API Requests & Responses):** 最外層統一使用 `camelCase`。在 Pydantic 中使用 `alias_generator = to_camel` 處理 Python `snake_case` 到 JSON `camelCase` 的自動轉換。
- **時間格式 (Date/Time):** 統一使用 ISO 8601 格式的字串 (例如：`2026-03-10T21:00:00Z`)。

### Process Patterns

**Error Handling Patterns:**

- **HTTP 回應結構 (HTTP Response Structure):**
  成功的請求回傳單純的 JSON object；失敗的請求統一拋出 FastAPI 的 `HTTPException`，格式為：

  ```json
  {
    "detail": {
      "code": "ERROR_CODE_STRING",
      "message": "Human readable message"
    }
  }
  ```
- **記錄原則 (Logging Principles):** 所有的受控錯誤 (Expected Errors) 記為 `WARNING`，未捕捉的例外 (Unexpected Exceptions) 記為 `ERROR` 並附帶 Stack Trace。

### Enforcement Guidelines

**All AI Agents MUST:**

- 嚴格遵守 Pydantic `alias_generator` 進行 JSON 序列化，不得在 Python 程式碼中手寫 camelCase 變數。
- 所有拋錯必須使用規範的結構，嚴禁直接回傳原生的 500 html 錯誤。
- 檔案與模組命名必須完全遵守 `snake_case` 且易於辨識。

## Project Structure & Boundaries

### Complete Project Directory Structure

```text
ai-agent-poc/
├── pyproject.toml           # 專案依賴與工具設定 (uv 管理)
├── .env                     # 本地開發環境變數 (不進版控)
├── .env.example             # 環境變數範例
├── .gitignore
├── README.md
├── cloudbuild.yaml          # Google Cloud Build 部署腳本
├── Dockerfile               # 應用程式容器化腳本
├── src/
│   ├── main.py              # FastAPI 應用程式進入點與啟動設定
│   ├── api/                 # API 路由層 (Routing Layer)
│   │   ├── dependencies.py  # 共享依賴注入 (如驗證、資料庫連線)
│   │   ├── routers/
│   │   │   ├── chat.py      # /chat 端點
│   │   │   └── health.py    # /health 端點
│   ├── agent/               # Pydantic AI 推理核心
│   │   ├── core.py          # 核心 Agent 定義與 Prompt 管理
│   │   └── models.py        # 專屬 Agent 的 Pydantic Schema
│   ├── mcp_client/          # MCP 外部工具通訊層
│   │   ├── connector.py     # MCP 連線與生命週期管理
│   │   └── tools.py         # 將外部 MCP 功能封裝為 Agent 可用的工具
│   ├── services/            # 商業邏輯與狀態持久化
│   │   └── session.py       # Firestore 對話記憶讀寫
│   ├── config/              # 環境變數與機密管理
│   │   └── settings.py      # pydantic-settings 定義 (含 Secret Manager 邏輯)
│   └── utils/               # 共用工具
│       ├── exceptions.py    # 自訂例外處理
│       └── observability.py # OpenTelemetry 與 Logging 封裝
└── tests/
    ├── conftest.py          # Pytest 共用 fixtures
    ├── unit/                # 單元測試 (含 Agent Mocking 測試)
    └── integration/         # 整合測試 (如真實啟動 FastAPI 或連接 Mock MCP)
```

### Architectural Boundaries

**API Boundaries:**

- **External API:** `src/api/routers/chat.py` 負責接收 HTTP 請求，進行輸入驗證，並呼叫 Agent 層，再將結果包裝成規範的 JSON 格式回傳。絕不在 API 層編寫底層工具邏輯。

**Component Boundaries:**

- **Agent vs. MCP Client:** `agent/core.py` 負責與 Gemini 模型溝通及決策分析；當需要外部資訊時，透過 `mcp_client/tools.py` 提供的介面執行，Agent 本身不需要知道 MCP JSON-RPC 的底層細節。
- **State Persistence:** `services/session.py` 是唯一允許與 Firestore 溝通的模組，其他模組需要存取歷史對話時，皆透過此 Service 取得。

### Requirements to Structure Mapping

**Feature/Epic Mapping:**

- **核心對話與推理 (MVP Core):** `src/api/routers/chat.py` -> `src/agent/core.py`
- **外部工具整合 (MCP Connectivity):** `src/mcp_client/connector.py`
- **狀態持久化 (State Persistence):** `src/services/session.py`

**Cross-Cutting Concerns:**

- **機密管理 (Secrets):** 統一由 `src/config/settings.py` 處理。
- **錯誤追蹤 (Observability):** 實作於 `src/utils/observability.py` 並於 `main.py` 掛載至全局。

### File Organization Patterns

- **Source Organization:** 將所有業務程式碼收斂在 `src/` 目錄下，避免專案根目錄過於雜亂，這是現代 Python 專案的標準做法。
- **Test Organization:** 測試代碼獨立於 `tests/`，並依據邊界區分為 `unit` (不依賴外部服務) 與 `integration`。

## Architecture Validation Results

### Coherence Validation ✅

**Decision Compatibility:**
All architectural decisions work together coherently. FastAPI and Pydantic AI are fully compatible. Cloud Run provides the required runtime environment, while Firestore safely handles state for the stateless API.

**Pattern Consistency:**
Implementation patterns strongly support the decisions, particularly the use of `pydantic-settings` for Configuration/Secret Manager abstraction and OpenTelemetry for NFR coverage.

**Structure Alignment:**
The project structure explicitly supports the separation of concerns (API -> Agent -> MCP Client), enabling the chosen architecture to be implemented systematically.

### Requirements Coverage Validation ✅

**Epic/Feature Coverage:**
The MVP Core functionality (Conversational AI, Tool Calling) is fully supported by the defined boundaries.

**Functional Requirements Coverage:**
All FRs delineated in the PRD (Chat API, MCP communication, History retrieval) map directly to specific directories and modules in the architecture structure.

**Non-Functional Requirements Coverage:**
NFRs are comprehensively addressed (FastAPI/uv for performance/cold-starts, OpenTelemetry for observability, Secret Manager for security).

### Implementation Readiness Validation ✅

**Decision Completeness:**
All critical decisions are documented, resolving ambiguities around state management and configuration.

**Structure Completeness:**
The directory structure is exhaustive for the MVP, capturing configuration, source, and testing environments.

**Pattern Completeness:**
Consistency rules for naming, routing, schemas, and error handling are robust enough for AI Agents or human developers to follow accurately.

### Gap Analysis Results

- No critical or blocking gaps identified.
- (Deferred) Vector database integration is intentionally deferred post-MVP.

### Validation Issues Addressed

No blocking issues found. The architecture aligns perfectly with the PRD and Technical Research constraints.

### Architecture Completeness Checklist

**✅ Requirements Analysis**

- [X] Project context thoroughly analyzed
- [X] Scale and complexity assessed
- [X] Technical constraints identified
- [X] Cross-cutting concerns mapped

**✅ Architectural Decisions**

- [X] Critical decisions documented with versions
- [X] Technology stack fully specified
- [X] Integration patterns defined
- [X] Performance considerations addressed

**✅ Implementation Patterns**

- [X] Naming conventions established
- [X] Structure patterns defined
- [X] Communication patterns specified
- [X] Process patterns documented

**✅ Project Structure**

- [X] Complete directory structure defined
- [X] Component boundaries established
- [X] Integration points mapped
- [X] Requirements to structure mapping complete

### Architecture Readiness Assessment

**Overall Status:** READY FOR IMPLEMENTATION

**Confidence Level:** HIGH

**Key Strengths:**

- Extremiely lightweight (FastAPI + Pydantic AI) optimized for Serverless Cloud Run cold starts < 3s.
- Clear separation of MCP Tool definitions from Agent reasoning logic.
- Type-safe inputs/outputs top-to-bottom.
- Minimal black-box dependencies.

**Areas for Future Enhancement:**

- Integration of a Vector database (like Cloud SQL with pgvector) for long-term memory (RAG).
- Complex Multi-agent orchestration strategies as domain boundaries grow.

### Implementation Handoff

**AI Agent Guidelines:**

- Follow all architectural decisions exactly as documented here.
- Use implementation patterns consistently across all components.
- Respect project structure and boundaries.
- Refer to this document for all architectural questions before executing implementation.

**First Implementation Priority:**
Project Setup. Execute the `uv init ai-agent-poc && uv add fastapi uvicorn pydantic-ai google-genai mcp` command and establish basic project structure before writing business logic.
