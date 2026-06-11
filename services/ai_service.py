import os
import json

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)


def analyze_job(request):

    prompt = f"""
You are TrustHire AI.

Analyse this job posting.

Return ONLY valid JSON.

Use exactly this format:

{{
    "trust_score": 0,
    "confidence": 0,
    "risk_level": "",
    "positive_signals": [],
    "red_flags": [],
    "reasoning": "",
    "recommendations": []
}}

Job Title:
{request.job_title}

Company:
{request.company_name}

Recruiter Email:
{request.recruiter_email}

Website:
{request.company_website}

Salary:
{request.salary}

Description:
{request.job_description}

Rules:

- Never invent information.
- Explain every score.
- If information is missing, reduce confidence.
- Return ONLY JSON.
"""

    response = client.chat.completions.create(
        model=os.getenv("OPENROUTER_MODEL"),
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        temperature=0.2,
    )

    result = response.choices[0].message.content

    try:
        return json.loads(result)
    except Exception:
        return {
            "trust_score": 50,
            "confidence": 30,
            "risk_level": "Unknown",
            "positive_signals": [],
            "red_flags": [
                "AI response could not be parsed"
            ],
            "reasoning": result,
            "recommendations": [
                "Review this job manually."
            ]
        }