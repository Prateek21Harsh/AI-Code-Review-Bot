from pydantic import BaseModel


class ReviewRequest(BaseModel):
    diff: str
    language: str = "unknown"
    context: str = ""


class ReviewComment(BaseModel):
    line: int
    suggestion: str
    severity: str  # "info", "warning", "critical"


class ReviewResponse(BaseModel):
    comments: list[ReviewComment]
    summary: str
