from fastapi import FastAPI

app = FastAPI(
    title="AI Resume Analyzer API",
    description="Resume Analysis and Job Recommendation System",
    version="1.0"
)


@app.get("/")
def home():
    return {
        "message": "AI Resume Analyzer API Running Successfully"
    }