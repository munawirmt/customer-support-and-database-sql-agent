# src/api/routes.py
from fastapi import APIRouter
from pydantic import BaseModel
from src.agents.graph import agent_app

router = APIRouter()

class ChatInput(BaseModel):
    message: str

@router.post("/chat")
async def chat(payload: ChatInput):
    output = agent_app.invoke({"user_query": payload.message})
    return {
        "answer": output["final_answer"],
        "sql_used": output.get("sql_query"),
        "db_data": output.get("db_result"),
        "policy_used": output.get("policy_context")
    }
