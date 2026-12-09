
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class PromptRequest(BaseModel):
    prompt: str


@router.post("/optimize")
def optimize_prompt(request: PromptRequest):

    original_prompt = request.prompt.strip()

    if not original_prompt:
        return {
            "error": "Please enter a prompt."
        }

    optimized_prompt = f"""
You are an expert AI assistant.

TASK:
{original_prompt}

INSTRUCTIONS:
1. Understand the user's objective.
2. Provide a clear and detailed response.
3. Organize the response logically.
4. Include relevant examples wherever useful.
5. Avoid unnecessary information.
6. Use simple and understandable language.

OUTPUT REQUIREMENTS:
- Structure the response using headings where appropriate.
- Make the response accurate and relevant.
- Follow the user's requirements carefully.
"""

    return {
        "original_prompt": original_prompt,
        "optimized_prompt": optimized_prompt.strip(),
        "status": "success"
    }
