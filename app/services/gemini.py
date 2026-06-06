import json

import google.generativeai as genai

from app.config import settings
from app.models import ReviewComment, ReviewResponse

genai.configure(api_key=settings.gemini_api_key)

PROMPT_TEMPLATE = """You are an expert code reviewer. Analyze the following code diff and provide actionable review comments.

Language: {language}
Context: {context}

Diff:
```
{diff}
```

Respond ONLY with valid JSON in this exact format (no markdown fencing):
{{
  "comments": [
    {{
      "line": <line_number_in_diff>,
      "suggestion": "<actionable suggestion>",
      "severity": "<info|warning|critical>"
    }}
  ],
  "summary": "<brief overall summary>"
}}

Rules:
- "line" should reference the line number from the diff where the change occurs.
- "severity" must be one of: "info", "warning", "critical".
- Keep suggestions concise and actionable.
- If the diff looks clean, return an empty comments array with a positive summary.
"""


async def review_diff(diff: str, language: str, context: str) -> ReviewResponse:
    model = genai.GenerativeModel(settings.gemini_model)

    prompt = PROMPT_TEMPLATE.format(
        diff=diff,
        language=language,
        context=context or "No additional context provided",
    )

    response = await model.generate_content_async(
        prompt,
        generation_config=genai.GenerationConfig(
            response_mime_type="application/json",
            temperature=0.3,
        ),
    )

    result = json.loads(response.text)

    comments = [ReviewComment(**c) for c in result.get("comments", [])]
    summary = result.get("summary", "No summary provided.")

    return ReviewResponse(comments=comments, summary=summary)
