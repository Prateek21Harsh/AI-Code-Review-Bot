from fastapi import APIRouter, HTTPException

from app.models import ReviewRequest, ReviewResponse
from app.services.gemini import review_diff

router = APIRouter()


@router.post("/review", response_model=ReviewResponse)
async def post_review(request: ReviewRequest):
    if not request.diff.strip():
        raise HTTPException(status_code=400, detail="diff must not be empty")

    try:
        result = await review_diff(
            diff=request.diff,
            language=request.language,
            context=request.context,
        )
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Gemini API error: {exc}")

    return result
