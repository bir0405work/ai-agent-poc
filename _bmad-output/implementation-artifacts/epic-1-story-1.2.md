# Story 1.2: 環境變數設定與驗證載入

Status: review

## Story

As a 管理員,
I want 系統於啟動時能透過 pydantic-settings 載入 `.env` 或 Secret Manager 中的變數,
So that 諸如 `GEMINI_API_KEY` 等敏感資訊不會被硬編碼於系統碼中。

## Acceptance Criteria

1. **Given** 在 `.env` 中設定了合法的 `GEMINI_API_KEY`
2. **When** FastAPI 應用程式啟動時
3. **Then** 系統能成功解析設定值且不報錯
4. **And** 若未提供必要的環境變數，系統應於啟動階段報錯停止

## Tasks / Subtasks

- [x] Task 1: 安裝 pydantic-settings 套件
  - [x] 在 requirements.txt 中加入 `pydantic-settings`
  - [x] 在 .venv 中安裝套件
- [x] Task 2: 建立設定模組 `src/config/settings.py`
  - [x] 建立 `src/config/__init__.py`
  - [x] 建立 `Settings` class，使用 pydantic-settings，欄位 `GEMINI_API_KEY` 為必填
  - [x] 設定 `model_config` 讀取 `.env` 檔 (`env_file=".env"`)
  - [x] 使用 `lru_cache` 建立 `get_settings()` 單例函式
- [x] Task 3: 建立環境變數範例文件
  - [x] 建立 `.env.example` 說明必填與選填的環境變數
  - [x] 確保 `.env` 與 `.venv` 加入 `.gitignore`
- [x] Task 4: 整合至 `src/main.py`
  - [x] 在應用程式啟動時呼叫 `get_settings()` 以觸發驗證
  - [x] 若缺少必填變數，應用程式應啟動失敗並顯示清楚錯誤訊息
- [x] Task 5: 撰寫測試 `tests/unit/test_settings.py`
  - [x] 測試正常載入 `GEMINI_API_KEY` 的情境
  - [x] 測試缺少 `GEMINI_API_KEY` 時應拋出 `ValidationError`

## Dev Notes

- **Architecture Patterns:** 依照 `architecture.md` 規定，所有機密管理由 `src/config/settings.py` 統一處理
- **Tech:** `pydantic-settings` v2，搭配 `BaseSettings` 與 `SettingsConfigDict`
- **Local Dev:** 讀取 `.env` 檔；Production 讀取 Cloud Secret Manager（此 story 只需實作 `.env` 部分）
- **Singleton:** 使用 `functools.lru_cache` 確保 `Settings` 只被實例化一次
- **No hardcoding:** 任何 API key 絕不寫死於程式碼中

## Dev Agent Record

### Agent Model Used

Gemini 2.5 Pro

### Debug Log References

### Completion Notes List
- 於 `requirements.txt` 新增 `pydantic-settings`
- 在 `src/config/settings.py` 中實作 `Settings`
- 建立 `.env.example` 與 `.gitignore`
- 將 `get_settings()` 載入流程串接至 `src/main.py`
- 補齊 `tests/unit/test_settings.py` 測試正常與缺少變數情境

### File List
- `requirements.txt` (Modified)
- `src/config/__init__.py` (New)
- `src/config/settings.py` (New)
- `.env.example` (New)
- `.gitignore` (New)
- `src/main.py` (Modified)
- `tests/unit/test_settings.py` (New)
