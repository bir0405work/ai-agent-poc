from src.agent.models import ChatRequest, ChatResponse

def test_chat_request_camel_case():
    request = ChatRequest(message="hello")
    dumped = request.model_dump(by_alias=True)
    assert dumped == {"message": "hello"}

def test_chat_response_camel_case():
    response = ChatResponse(reply="hello world")
    dumped = response.model_dump(by_alias=True)
    assert dumped == {"reply": "hello world"}

    # Also test that it can be created from camelCase
    response2 = ChatResponse.model_validate({"reply": "hi"})
    assert response2.reply == "hi"

