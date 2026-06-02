from fastapi import APIRouter, HTTPException
from src.agent.models import ChatRequest, ChatResponse
from src.agent.core import agent

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        # 呼叫 Agent 並取得結果
        result = await agent.run(request.message)
        return ChatResponse(reply=result.data)
    except Exception as e:
        # 根據規範，錯誤時拋出 500 error 並以標準化格式顯示 LLM_ERROR
        raise HTTPException(
            status_code=500,
            detail={"code": "LLM_ERROR", "message": str(e)}
        )
