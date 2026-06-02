import os
import sys
from fastapi import FastAPI
import uvicorn
from pydantic import ValidationError

from src.api.routers.health import router as health_router
from src.api.routers.chat import router as chat_router
from src.config.settings import get_settings

try:
    # 啟動時先載入設定以觸發驗證
    settings = get_settings()
except ValidationError as e:
    print(f"環境變數驗證失敗，無法啟動應用程式。缺少或不合法變數：\n{e}", file=sys.stderr)
    sys.exit(1)

app = FastAPI(title="MCP Agent Cloud Run Service")

# Mount routers
app.include_router(health_router)
app.include_router(chat_router)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
