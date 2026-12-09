
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class PlaygroundRequest(BaseModel):
    prompt: str
    technique: str = "zero-shot"
    role: str = "Helpful AI Assistant"


@router.post("/playground")
def run_playground(request: PlaygroundRequest):

    prompt = request.prompt.strip()

    if not prompt:
        return {
            "error": "Please enter a prompt."
        }

    technique = request.technique.lower()

    if technique == "zero-shot":
        generated_prompt = f"""
ROLE:
{request.role}

TASK:
{prompt}

INSTRUCTIONS:
1. Understand the task carefully.
2. Provide a direct and accurate response.
3. Use clear and simple language.
4. Organize the answer logically.

TECHNIQUE:
Zero-shot prompting - Complete the task without providing examples.
"""

    elif technique == "few-shot":
        generated_prompt = f"""
ROLE:
{request.role}

TASK:
{prompt}

EXAMPLES:
Example 1:
Input: Explain photosynthesis.
Output: Explain how plants convert sunlight into energy.

Example 2:
Input: Explain gravity.
Output: Describe how objects attract each other.

INSTRUCTIONS:
Follow the pattern demonstrated in the examples.

TECHNIQUE:
Few-shot prompting - Use examples to guide the response.
"""

    elif technique == "role":
        generated_prompt = f"""
ROLE:
Act as {request.role}.

TASK:
{prompt}

INSTRUCTIONS:
1. Respond according to your assigned role.
2. Use relevant knowledge and expertise.
3. Provide a clear and useful response.
4. Include examples where appropriate.

TECHNIQUE:
Role prompting - Assign a specific identity or expertise to the AI.
"""

    elif technique == "chain-of-thought":
        generated_prompt = f"""
ROLE:
{request.role}

TASK:
{prompt}

INSTRUCTIONS:
1. Break the problem into smaller steps.
2. Examine the relevant information.
3. Check the result for consistency.
4. Present a clear explanation and final answer.

TECHNIQUE:
Step-by-step reasoning - Structure the problem-solving process.
"""

    else:
        return {
            "error": "Invalid prompting technique."
        }

    return {
        "original_prompt": prompt,
        "technique": technique,
        "role": request.role,
        "generated_prompt": generated_prompt.strip(),
        "status": "success"
    }
