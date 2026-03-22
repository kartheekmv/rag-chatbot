from fastapi import FastAPI
from app.api.routes import router
from app.core.logging import setup_logging

setup_logging()

app = FastAPI(title="RAG Interview Chatbot")

@app.get("/")
def root():
    return {"status": "ok"}

app.include_router(router)