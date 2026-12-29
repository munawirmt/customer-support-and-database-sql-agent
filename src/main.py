# src/main.py
from fastapi import FastAPI
from src.api.routes import router

app = FastAPI(title="Enterprise AI Support & SQL Agent")
app.include_router(router, prefix="/api")

@app.get("/health")
def health():
    return {"status": "running"}
