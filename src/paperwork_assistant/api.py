from fastapi import FastAPI, Depends
from pydantic import BaseModel
from paperwork_assistant.llm import ClaudeClient
from paperwork_assistant.config import Settings
from fastapi.responses import StreamingResponse
import logging

logging.basicConfig(level=logging.INFO)
app = FastAPI()

class AskRequest(BaseModel):
    question: str

class AskResponse(BaseModel):
    answer: str
    sources: list[str]

def get_llm() -> ClaudeClient:
    return ClaudeClient(settings=Settings())
  
@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(req: AskRequest, llm: ClaudeClient = Depends(get_llm)) -> AskResponse:
    return AskResponse(answer=llm.ask(req.question), sources=[])

@app.post("/ask/stream")
def ask_stream(req: AskRequest, llm: ClaudeClient = Depends(get_llm)) -> StreamingResponse:
    return StreamingResponse(llm.stream(req.question), media_type="text/plain")
