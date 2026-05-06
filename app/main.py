from fastapi import FastAPI
from pydantic import BaseModel

from app.services.llm_local import extract_error_info
from app.services.llm_gemini import generate_fix
from app.services.retriever import (
    retrieve_multi_query,
    rerank_docs
)

app = FastAPI()

class ErrorInput(BaseModel):
    log: str


@app.post("/debug")
def debug_error(input: ErrorInput):

    try:
        # Step 1: Extract structured error info
        error_info = extract_error_info(input.log)

        # Step 2: Generate multiple retrieval queries
        queries = [
            input.log,
            error_info["error_type"],
            error_info["error_type"] + " fix",
            error_info["error_type"] + " causes"
        ]

        # Step 3: Retrieve documents
        docs = retrieve_multi_query(queries)

        # Step 4: Re-rank documents
        docs = rerank_docs(
            error_info["error_type"],
            docs
        )

        # Step 5: Generate solution
        result = generate_fix(error_info, docs)

        return {
            "error_info": error_info,
            "retrieved_info": docs,
            "solution": result
        }

    except Exception as e:
        return {
            "error": str(e)
        }