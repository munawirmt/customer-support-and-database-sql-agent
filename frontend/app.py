import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import streamlit as st
from src.agents.graph import agent_app, rag

st.set_page_config(page_title="Enterprise AI Agent", page_icon="🤖", layout="wide")
st.title("🤖 Enterprise Support, SQL & Multi-Doc RAG AI Agent")

# --- Sidebar: Multi-file PDF & TXT Upload ---
with st.sidebar:
    st.header("📂 Knowledge Base (RAG)")
    st.write("Upload company policies, manuals, or guides (.pdf / .txt)")
    uploaded_files = st.file_uploader(
        "Choose files", type=["pdf", "txt"], accept_multiple_files=True
    )
    if uploaded_files:
        docs_dir = Path("docs")
        docs_dir.mkdir(exist_ok=True)
        for file in uploaded_files:
            file_path = docs_dir / file.name
            file_path.write_bytes(file.getbuffer())
        rag.reload_docs()
        st.success(f"✅ Loaded {len(uploaded_files)} file(s) into Knowledge Base!")

    st.divider()
    st.subheader("📑 Active Documents:")
    active_files = list(Path("docs").glob("*.*"))
    for f in active_files:
        st.caption(f"• {f.name}")

# --- Main Chat Interface ---
if "history" not in st.session_state:
    st.session_state.history = []

for msg in st.session_state.history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("debug"):
            with st.expander("🛠️ AI Agent Execution Trace (SQL & RAG)"):
                if msg["debug"]["sql"]:
                    st.markdown("**Generated SQL:**")
                    st.code(msg["debug"]["sql"], language="sql")
                    st.markdown("**Database Output:**")
                    st.text(msg["debug"]["db"])
                st.markdown("**Retrieved Document Chunks (RAG):**")
                st.info(msg["debug"]["policy"])

if prompt := st.chat_input("Ask anything about orders, customers, or uploaded PDFs..."):
    st.session_state.history.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Agent is querying SQL DB & Knowledge Base..."):
            try:
                output = agent_app.invoke({"user_query": prompt})
                answer = output["final_answer"]
                st.markdown(answer)

                debug_info = {
                    "sql": output.get("sql_query"),
                    "db": output.get("db_result"),
                    "policy": output.get("policy_context")
                }
                with st.expander("🛠️ AI Agent Execution Trace (SQL & RAG)"):
                    if debug_info["sql"]:
                        st.markdown("**Generated SQL:**")
                        st.code(debug_info["sql"], language="sql")
                        st.markdown("**Database Output:**")
                        st.text(debug_info["db"])
                    st.markdown("**Retrieved Document Chunks (RAG):**")
                    st.info(debug_info["policy"])

                st.session_state.history.append({
                    "role": "assistant",
                    "content": answer,
                    "debug": debug_info
                })
            except Exception as e:
                st.error(f"Error: {e}")
