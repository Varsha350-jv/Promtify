
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.optimizer import router as optimizer_router
from app.evaluator import router as evaluator_router
from app.playground import router as playground_router
from app.library import router as library_router

app = FastAPI(
    title="Promptify AI API",
    description="Backend API for the Promptify AI Prompt Engineering Studio",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(optimizer_router, prefix="/api")
app.include_router(evaluator_router, prefix="/api")
app.include_router(playground_router, prefix="/api")
app.include_router(library_router, prefix="/api")


@app.get("/")
def home():
    return {
        "message": "Welcome to Promptify AI!",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
