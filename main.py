from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from pydantic import BaseModel

from services.ai_service import analyze_job

load_dotenv()


class JobAnalysisRequest(BaseModel):
    job_title: str
    company_name: str
    recruiter_email: str
    company_website: str
    salary: str
    job_description: str


app = FastAPI(
    title="TrustHire AI Backend",
    version="2.0.0",
    description="AI-powered Job Scam Detection Backend",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:3000",
    "http://localhost:5173",
    "http://127.0.0.1:3000",
    "https://trust-hire-ai-frontend.vercel.app",
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "app": "TrustHire AI Backend",
        "status": "running",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
    }


@app.post("/api/analyze")
def analyze(request: JobAnalysisRequest):

    try:
        ai_result = analyze_job(request)

        return {
            "success": True,
            "result": ai_result,
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e),
        }