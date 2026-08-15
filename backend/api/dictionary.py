"""POST /lookup — word -> definition."""

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from dictionary.adapters import lookup as dictionary_lookup
from models.schemas import DictionaryEntry, LookupRequest

router = APIRouter()


@router.post("/lookup")
def lookup(request: LookupRequest):
    try:
        entry = dictionary_lookup(request.word, request.language)
    except ValueError as e:
        return JSONResponse(status_code=400, content={"error": str(e)})

    if entry is None:
        return JSONResponse(
            status_code=404, content={"error": f"No definition found for '{request.word}'"}
        )

    return DictionaryEntry(**entry)
