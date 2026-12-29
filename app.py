import spaces
import gradio as gr
from pathlib import Path
from src.agents.graph import agent_app, rag

def upload_files(files):
    if not files:
        return "No files uploaded."
    docs_dir = Path("docs")
    docs_dir.mkdir(exist_ok=True)
    for file_path in files:
        src_path = Path(file_path)
        dest_path = docs_dir / src_path.name
        dest_path.write_bytes(src_path.read_bytes())
    rag.reload_docs()
    return f"✅ Loaded {len(files)} document(s) into RAG Knowledge Base!"

@spaces.GPU
def chat_fn(message, history):
    output = agent_app.invoke({"user_query": message})
    answer = output["final_answer"]
    sql = output.get("sql_query")
    db_data = output.get("db_result")
    policy = output.get("policy_context")

    debug_text = "\n\n---\n### 🛠️ AI Execution Trace\n"
    if sql:
        debug_text += f"**Generated SQL:** `{sql}`\n**DB Result:** `{db_data}`\n"
    debug_text += f"**Retrieved Policy (RAG):**\n> {policy}"
    return answer + debug_text

with gr.Blocks(title="Enterprise SQL & RAG AI Agent") as demo:
    gr.Markdown("# 🤖 Enterprise Customer Support, SQL & Multi-Doc RAG AI Agent")
    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### 📂 Upload Knowledge Base (.pdf / .txt)")
            file_input = gr.File(file_count="multiple", file_types=[".pdf", ".txt"])
            upload_btn = gr.Button("Upload & Index Docs", variant="primary")
            upload_status = gr.Textbox(label="Status", interactive=False)
            upload_btn.click(upload_files, inputs=[file_input], outputs=[upload_status])
        with gr.Column(scale=3):
            gr.ChatInterface(
                fn=chat_fn,
                examples=[
                    "What is the status of Rahul Menon's orders?",
                    "Rahul Menon bought a Mechanical Keyboard. Is he eligible for free return pickup?",
                    "Show me all cancelled orders."
                ]
            )

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860, theme=gr.themes.Soft())
