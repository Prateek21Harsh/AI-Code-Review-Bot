from fastapi import FastAPI

from app.routes.review import router

app = FastAPI(
    title="AI Code Review Bot",
    description="REST API that accepts code diffs and uses Gemini to provide review comments",
    version="1.0.0",
)

app.include_router(router)


@app.get("/health")
async def health():
    return {"status": "ok"}
