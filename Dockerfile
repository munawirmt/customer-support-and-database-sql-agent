FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Hugging Face-ൽ പെർമിഷൻ എറർ വരാതിരിക്കാൻ
RUN mkdir -p /app/data /app/docs && chmod -R 777 /app/data /app/docs

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

COPY . .

# ഡാറ്റാബേസ് തയ്യാറാക്കുന്നു
RUN uv run python -m src.database.seed_db

# Hugging Face Spaces-ന്റെ ഡിഫോൾട്ട് പോർട്ട് 7860 ആണ്
EXPOSE 7860

CMD ["uv", "run", "streamlit", "run", "frontend/app.py", "--server.port=7860", "--server.address=0.0.0.0"]
