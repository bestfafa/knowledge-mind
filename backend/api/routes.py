from fastapi import APIRouter
from agents.orchestrator import run_pipeline

router = APIRouter()

@router.post("/ask")
async def ask(question: str):
    result = run_pipeline(question)
    return {"result": result}
