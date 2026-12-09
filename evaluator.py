
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class EvaluationRequest(BaseModel):
    prompt: str


@router.post("/evaluate")
def evaluate_prompt(request: EvaluationRequest):

    prompt = request.prompt.strip()

    if not prompt:
        return {
            "error": "Please enter a prompt."
        }

    words = prompt.split()
    word_count = len(words)

    # Clarity score
    clarity = 20 if len(words) >= 5 else 10

    # Specificity score
    specificity = 20 if any(
        word in prompt.lower()
        for word in ["create", "write", "explain", "generate", "analyze", "design"]
    ) else 10

    # Context score
    context = 20 if word_count >= 15 else 10

    # Structure score
    structure = 20 if any(
        word in prompt.lower()
        for word in ["steps", "format", "list", "headings", "examples"]
    ) else 10

    # Completeness score
    completeness = 20 if word_count >= 20 else 10

    total_score = (
        clarity
        + specificity
        + context
        + structure
        + completeness
    )

    suggestions = []

    if clarity < 20:
        suggestions.append("Make your instructions clearer and easier to understand.")

    if specificity < 20:
        suggestions.append("Use specific action words such as write, create, explain or generate.")

    if context < 20:
        suggestions.append("Provide more background information and context.")

    if structure < 20:
        suggestions.append("Mention your preferred format, headings, steps or examples.")

    if completeness < 20:
        suggestions.append("Add more details about your expected output.")

    if total_score >= 80:
        quality = "Excellent"
    elif total_score >= 60:
        quality = "Good"
    elif total_score >= 40:
        quality = "Average"
    else:
        quality = "Needs Improvement"

    return {
        "original_prompt": prompt,
        "score": total_score,
        "quality": quality,
        "word_count": word_count,
        "breakdown": {
            "clarity": clarity,
            "specificity": specificity,
            "context": context,
            "structure": structure,
            "completeness": completeness
        },
        "suggestions": suggestions
    }
