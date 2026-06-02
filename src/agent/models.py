from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel

class ChatRequest(BaseModel):
    message: str

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True
    )

class ChatResponse(BaseModel):
    reply: str

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True
    )
