import json
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def parse_resume_with_gemini(resume_text):

    prompt = f"""
You are an expert HR recruiter.

Extract the following information from this resume.

Return ONLY valid JSON.

Fields:

name

email

phone

skills

education

experience

projects

certifications

Resume:

{resume_text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    text = response.text.strip()

    # Remove markdown code fences if Gemini returns them
    if text.startswith("```"):
        text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)