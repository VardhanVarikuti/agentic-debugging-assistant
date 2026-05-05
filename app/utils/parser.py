import json
import re

def extract_json(text: str):
    try:
        # Remove markdown ```json ```
        text = re.sub(r"```json|```", "", text).strip()
        
        # Extract JSON object
        json_match = re.search(r"\{.*\}", text, re.DOTALL)
        
        if json_match:
            return json.loads(json_match.group())
        
        return {"error": "Invalid JSON format"}

    except Exception as e:
        return {"error": str(e)}