# Epic 3: 系統可觀測性與對話記憶 (Observability & State Persistence)
維運人員可完整追蹤每筆請求的 Latency 與狀態（包含 Token）；系統具備雲端持久化能力，讓未來的對話保留上下文。
**FRs covered:** FR8
---

## Story 3.1: Firestore Session 記憶機制實作

As a 終端用戶,
I want 我的每一次對話紀錄都能被儲存起來,
So that 當我發送後續對話時，系統能記得我剛剛講過的話。

**Acceptance Criteria:**

- **Given** 使用者帶有一個特定的 session_id 呼叫 `/chat`
- **When** Pydantic AI 完成一輪對話生成
- **Then** 該對話陣列會被序列化 (JSON) 並寫入至 Cloud Firestore
- **And** 下次同一個 session_id 呼叫時，系統能先從 Firestore 拉回先前的歷史對話
