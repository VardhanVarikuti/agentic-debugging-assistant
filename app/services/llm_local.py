import requests
from app.utils.parser import extract_json

LM_STUDIO_URL = 'http://localhost:1234/v1/chat/completions'

def extract_error_info(log: str):
    prompt=f"""
    Extract the following from the error log:
    - error_type
    - programming_language (guess if needed)
    - short description

    Error:
    {log}

    Output in JOSN.
    """

    response = requests.post(LM_STUDIO_URL,
                           json={
                               "model": "local-model",
                               "messages": [{"role":  "user", "content": prompt}]
                                }
                            )
    
    raw = response.json()["choices"][0]["message"]["content"]
    return extract_json(raw)