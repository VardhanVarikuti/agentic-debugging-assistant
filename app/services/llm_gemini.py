from google import genai
from google.genai.errors import ServerError
import os
import time
from dotenv import load_dotenv

from app.utils.parser import extract_json

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_fix(error_info, context):
    prompt = f"""
      You are an expert AI debugging assistant.

      Your task is to analyze software errors using the provided error information and retrieved documentation.

      ERROR INFORMATION:
      {error_info}

      RETRIEVED DOCUMENTATION:
      {context}

      INSTRUCTIONS:
      - Base your reasoning primarily on the retrieved documentation.
      - If retrieved information is insufficient, clearly reduce confidence.
      - Do NOT hallucinate unsupported fixes.
      - Prefer precise and actionable debugging steps.
      - If multiple root causes are possible, mention the most likely one.
      - Confidence must reflect how reliable the diagnosis is.

      STRICT OUTPUT RULES:
      - Output ONLY valid JSON
      - Use snake_case keys
      - No markdown
      - No extra text

      OUTPUT FORMAT:
      {{
        "root_cause": "",
        "fix_steps": [],
        "explanation": "",
        "confidence": 0.0
      }}
      """
    retries = 3
    for attemp in range(retries):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            parsed_response = extract_json(response.text)
            return parsed_response
        except ServerError as e:
            print(f"Gemini overloaded. Retry {attemp+1}/{retries}")

            if attemp < retries -1:
                time.sleep(2)

            else:
                return{
                    "error": "Gemini temporarily unavailable",
                    "details": str(e)
                }
