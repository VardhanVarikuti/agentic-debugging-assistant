import os
import google.generativeai as genai
from dotenv import load_dotenv

from app.utils.parser import extract_json

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def generate_fix(error_info, context):
    prompt = f"""
    You are an expert debugging assistant.

    Error Info:
    {error_info}

    Retrieved Docs:
    {context}

    STRICT RULES:
    - Output ONLY valid JSON
    - Use snake_case keys
    - Do NOT use markdown

    Format:
    {{
    "root_cause": "",
    "fix_steps": [],
    "explanation": "",
    "confidence": 0.0
    }}
    """

    response = model.generate_content(prompt)
    raw = response.text

    return extract_json(raw)