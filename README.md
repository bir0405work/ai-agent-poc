# 🤖 AI Agent POC (FastAPI & Pydantic-AI)

本專案是一個基於 **FastAPI** 與 **Pydantic-AI** 框架構建的 AI Agent 概念驗證 (POC)。它被設計為一個輕量級的 MCP Agent API 服務，支持本地快速開發與調試，並提供 Dockerfile 以方便直接部署至 Google Cloud Run。

---

## 🎯 核心功能與技術棧

* **FastAPI**: 用於提供高性能的非同步 API 路由與健康檢查。
* **Pydantic-AI**: 用於與 Gemini 1.5 Flash 模型進行結構化、類型安全的互動。
* **環境變數驗證**: 啟動時自動透過 Pydantic-settings 驗證必要環境變數，避免配置缺失導致運行異常。
* **Cloud Run 支援**: 提供容器化配置文件 (`Dockerfile`)，便於在雲端進行無伺服器 (Serverless) 部署。

---

## 📂 專案目錄結構

```text
ai-agent-poc/
├── src/
│   ├── agent/             # Agent 核心邏輯與 Pydantic-AI 模型定義
│   │   ├── core.py        # 初始化 GeminiModel 與 Agent 實例
│   │   └── models.py      # 定義 Pydantic 資料模型（請求與回應）
│   ├── api/               # API 路由設計
│   │   └── routers/
│   │       ├── health.py  # 健康檢查 API (`/health`)
│   │       └── chat.py    # 聊天互動 API (`/chat`)
│   ├── config/            # 應用程式設定讀取與環境變數驗證
│   └── main.py            # 應用程式主入口 (FastAPI & Uvicorn 啟動器)
├── tests/                 # 單元測試與整合測試
├── docs/                  # 專案說明與開發文件
├── dev.md / master.md     # BMAD 基準測試與評估 Agent 的載入配置
├── requirements.txt       # Python 套件相依清單
├── Dockerfile             # 容器化部署設定
└── .env.example           # 環境變數配置範本
```

---

## 🚀 快速開始

### 1. 配置環境變數

在專案根目錄下，將 `.env.example` 複製一份並命名為 `.env`，然後填入您的 Google Gemini API Key：

```bash
cp .env.example .env
```

編輯 `.env`：
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 2. 安裝依賴並運行

您可以使用 Python 虛擬環境 (`venv`) 或是專案內的依賴工具來運行：

```bash
# 建立並啟用虛擬環境
python3 -m venv .venv
source .venv/bin/activate

# 安裝相依套件
pip install -r requirements.txt

# 啟動 FastAPI 服務
python -m src.main
```
預設服務將會啟動於 `http://localhost:8080`。

---

## 🔌 API 介面說明

### 1. 健康檢查 (Health Check)
* **URL**: `GET /health`
* **說明**: 確認服務是否正常運作。
* **回應**:
  ```json
  {
    "status": "healthy"
  }
  ```

### 2. 聊天對話 (Chat)
* **URL**: `POST /chat`
* **Header**: `Content-Type: application/json`
* **請求範例**:
  ```json
  {
    "message": "請用繁體中文自我介紹。"
  }
  ```
* **回應範例**:
  ```json
  {
    "reply": "你好！我是你的 AI 助理..."
  }
  ```

---

## 🧪 測試與評估

### 執行單元測試
專案已內建相關的單元與整合測試，可以使用 `pytest` 執行：
```bash
pytest tests/
```

### BMAD 基準評估工具
本專案包含 `dev.md` 與 `master.md` 配置，可用於啟動 BMAD Agent 測試框架：
* `dev.md`：用於開發模式的 Agent 設定。
* `master.md`：用於評估/基準模式的 Agent 設定。
