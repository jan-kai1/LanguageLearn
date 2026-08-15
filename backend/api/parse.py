"""POST /parse — text -> vocab + grammar."""

from fastapi import APIRouter
from fastapi.responses import JSONResponse
from pydantic import ValidationError

from llm.parser import parse_text
from models.schemas import ParseRequest, ParseResponse
from tokenizer.base import tokenize

router = APIRouter()


@router.post("/parse")
def parse(request: ParseRequest):
    try:
        tokens = tokenize(request.text, request.language)
    except ValueError as e:
        return JSONResponse(status_code=400, content={"error": str(e)})

    result = parse_text(request.text, request.language, tokens)

    if "error" in result:
        return JSONResponse(status_code=502, content={"error": result["error"]})

    try:
        return ParseResponse(**result)
    except ValidationError as e:
        return JSONResponse(
            status_code=502, content={"error": f"Malformed LLM output: {e}"}
        )
