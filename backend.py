from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI(title="LM Studio Streaming API")

client = OpenAI(
    base_url="http://192.168.18.137:1234/v1",
    api_key="lm-studio",
)

class ChatRequest(BaseModel):
    messages: list[dict]
    temperature: float = 0.2
    max_tokens: int = 1024

@app.post("/chat/stream")
def chat_stream(req: ChatRequest):
    def token_generator():
        try:
            stream = client.chat.completions.create(
                model="local-model",
                messages=req.messages,
                temperature=req.temperature,
                max_tokens=req.max_tokens,
                stream=True,
            )
            for chunk in stream:
                content = chunk.choices[0].delta.content
                if content:
                    yield content
        except Exception as e:
            yield f"\n\n **Error:** {e}"

    return StreamingResponse(token_generator(), media_type="text/plain")

