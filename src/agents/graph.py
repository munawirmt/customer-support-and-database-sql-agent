from typing import TypedDict, Optional
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI
from configs.settings import settings
from src.database.db_manager import DatabaseManager
from src.rag.vector_store import PolicyVectorStore

class AgentState(TypedDict):
    user_query: str
    sql_query: Optional[str]
    db_result: Optional[str]
    policy_context: Optional[str]
    final_answer: str

llm = ChatGoogleGenerativeAI(
    model=settings.MODEL_NAME,
    google_api_key=settings.GEMINI_API_KEY,
    temperature=0
)
db = DatabaseManager()
rag = PolicyVectorStore()

def extract_text(content) -> str:
    if isinstance(content, list):
        return "".join([block.get("text", "") if isinstance(block, dict) else str(block) for block in content])
    return str(content)

def retrieve_context_node(state: AgentState) -> AgentState:
    query = state["user_query"]
    policy_docs = rag.search_policy(query)
    schema = db.get_schema()

    sql_prompt = f"""
    You are a SQLite expert. Write a valid SQLite SELECT query to answer the user's question based on the schema below.
    If the question is ONLY about general policies and needs NO database lookup, return 'NO_SQL'.
    Return ONLY raw SQL without markdown backticks.

    Schema:
    {schema}

    Question: {query}
    """
    raw_sql = extract_text(llm.invoke(sql_prompt).content)
    sql_res = raw_sql.strip().replace("`sql", "").replace("`", "").strip()

    if sql_res == "NO_SQL":
        return {"sql_query": None, "db_result": None, "policy_context": policy_docs}

    db_data = db.run_safe_select(sql_res)
    return {"sql_query": sql_res, "db_result": db_data, "policy_context": policy_docs}

def generate_answer_node(state: AgentState) -> AgentState:
    prompt = f"""
    You are a senior Enterprise Customer Support AI Agent.
    Combine the Database Information and Company Policy below to give a clear, accurate, and polite answer.

    User Question: {state['user_query']}
    Database Result: {state.get('db_result')}
    Relevant Company Policies: {state.get('policy_context')}
    """
    answer = extract_text(llm.invoke(prompt).content)
    return {"final_answer": answer}

workflow = StateGraph(AgentState)
workflow.add_node("retrieve", retrieve_context_node)
workflow.add_node("respond", generate_answer_node)

workflow.set_entry_point("retrieve")
workflow.add_edge("retrieve", "respond")
workflow.add_edge("respond", END)

agent_app = workflow.compile()
