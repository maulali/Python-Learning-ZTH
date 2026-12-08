
from fastapi import FastAPI
from backend.routes import router

app = FastAPI(
    title="Multi Document RAG API",
    description="Chat with Multiple Documents",
    version="1.0"
)

app.include_router(
    router,
    prefix="/api",
    tags=["Documents"]
)


@app.get("/")
def home():
    return {
        "message": "Multi Document RAG API is running!"
    }
