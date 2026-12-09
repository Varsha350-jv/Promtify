
import sqlite3
import os

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

# Create database inside the backend folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE_PATH = os.path.join(BASE_DIR, "promptify.db")


# Create database and table
def create_database():
    connection = sqlite3.connect(DATABASE_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS prompts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            prompt TEXT NOT NULL,
            category TEXT DEFAULT 'General',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


create_database()


# Request model
class PromptRequest(BaseModel):
    title: str
    prompt: str
    category: str = "General"


# Save a prompt
@router.post("/library")
def save_prompt(request: PromptRequest):

    title = request.title.strip()
    prompt = request.prompt.strip()
    category = request.category.strip() or "General"

    if not title or not prompt:
        return {
            "error": "Title and prompt are required."
        }

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO prompts (title, prompt, category)
        VALUES (?, ?, ?)
        """,
        (title, prompt, category)
    )

    connection.commit()
    prompt_id = cursor.lastrowid
    connection.close()

    return {
        "message": "Prompt saved successfully!",
        "id": prompt_id,
        "status": "success"
    }


# Get all saved prompts
@router.get("/library")
def get_prompts(search: str = ""):

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT * FROM prompts
        WHERE title LIKE ? OR prompt LIKE ? OR category LIKE ?
        ORDER BY created_at DESC
        """,
        (
            f"%{search}%",
            f"%{search}%",
            f"%{search}%"
        )
    )

    prompts = [dict(row) for row in cursor.fetchall()]
    connection.close()

    return {
        "prompts": prompts,
        "total": len(prompts)
    }


# Delete a saved prompt
@router.delete("/library/{prompt_id}")
def delete_prompt(prompt_id: int):

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM prompts WHERE id = ?",
        (prompt_id,)
    )

    deleted = cursor.rowcount

    connection.commit()
    connection.close()

    if deleted == 0:
        return {
            "error": "Prompt not found."
        }

    return {
        "message": "Prompt deleted successfully!",
        "status": "success"
    }
