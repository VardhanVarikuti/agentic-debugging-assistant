from fastapi import FastAPI
from pydantic import BaseModel

from app.services.llm_local import extract_errot_info
from app.services.llm_gemini import generate_fix
from app.services.retriever import retrieve

app = FastAPI()

class ErrorInput(BaseModel):
    log : str

@app.post("/debug")
def debug_error(input : ErrorInput):

    error_info = extract_errot_info(input.log)

    docs = retrieve(input.log)

    result = generate_fix(error_info, docs)

    return {
        "error_info": error_info,
        "retrieved_info": docs,
        "solution": result
    }
