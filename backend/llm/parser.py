"""Prompt: extract vocabulary and grammar patterns from a passage of text."""

import json
import re

from llm.client import OllamaError, chat

SYSTEM_PROMPT = """You are a linguistic analysis engine for a language learning app. \
You are given a passage of Chinese or Japanese text along with a pre-computed list of \
word-segmented tokens. Your job is to extract vocabulary and grammar patterns from the \
passage and return them as JSON.

Rules:
- Use the provided token list as the source of truth for word boundaries. Do not invent \
words that are not present in the tokens or split tokens differently.
- "vocabulary" must only include content words worth studying (nouns, verbs, adjectives, \
adverbs, fixed expressions). Skip punctuation and trivial function words unless they are \
part of a grammar pattern.
- Rate difficulty as:
    - beginner: HSK 1-2
    - intermediate: HSK 3-4  
    - advanced: HSK 5-6
- "context_sentence" must be the exact sentence from the passage in which the word appears.
- "grammar_patterns" should cover notable grammatical structures (particles, verb forms, \
sentence patterns, etc.), each with a short explanation and every instance of that pattern \
found in the passage, quoted exactly as it appears.
- - ALL "explanation" fields MUST be written in English only. \
This is mandatory regardless of the input language. \
Never use Chinese characters, Japanese characters, or any non-Latin script in explanations.
- Return ONLY valid JSON matching the schema below. No preamble, no markdown code fences, \
no commentary before or after the JSON.


Schema:
{
  "vocabulary": [
    {
      "word": string,
      "pos": string,
      "difficulty": "beginner" | "intermediate" | "advanced",
      "context_sentence": string
    }
  ],
  "grammar_patterns": [
    {
      "pattern": string,
      "explanation": string,
      "instances": [string]
    }
  ]
}"""

USER_PROMPT_TEMPLATE = """Language: {language}

Tokens:
{tokens}

Passage:
{text}

Extract the vocabulary and grammar patterns as JSON following the schema exactly."""


def _strip_json_fences(raw: str) -> str:
    stripped = raw.strip()
    stripped = re.sub(r"^```(?:json)?\s*", "", stripped)
    stripped = re.sub(r"\s*```$", "", stripped)
    return stripped.strip()


def parse_text(text: str, language: str, tokens: list[str]) -> dict:
    """Call the LLM to extract vocabulary and grammar patterns from a passage.

    Returns { "vocabulary": [...], "grammar_patterns": [...] } on success, or
    { "error": str } if the LLM call fails or the response isn't valid JSON.
    """
    user_prompt = USER_PROMPT_TEMPLATE.format(
        language=language,
        tokens=json.dumps(tokens, ensure_ascii=False),
        text=text,
    )

    try:
        raw_response = chat(SYSTEM_PROMPT, user_prompt)
    except OllamaError as e:
        return {"error": str(e)}

    try:
        return json.loads(_strip_json_fences(raw_response))
    except json.JSONDecodeError as e:
        return {"error": f"Failed to parse LLM response as JSON: {e}"}