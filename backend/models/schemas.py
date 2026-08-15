"""Pydantic schemas — single source of truth. Import from here everywhere."""

from typing import Literal

from pydantic import BaseModel

Language = Literal["zh", "ja"]
Difficulty = Literal["beginner", "intermediate", "advanced"]


class VocabItem(BaseModel):
    word: str
    pos: str
    difficulty: Difficulty
    context_sentence: str


class GrammarPoint(BaseModel):
    pattern: str
    explanation: str
    instances: list[str]


class ParseRequest(BaseModel):
    text: str
    language: Language


class ParseResponse(BaseModel):
    vocabulary: list[VocabItem]
    grammar_patterns: list[GrammarPoint]


class LookupRequest(BaseModel):
    word: str
    language: Language


class DictionaryEntry(BaseModel):
    word: str
    reading: str
    pos: str
    definitions: list[str]
    examples: list[str]
    source: Literal["cedict", "jmdict"]
