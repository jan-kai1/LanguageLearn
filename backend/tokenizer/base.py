"""Tokenizer interface: tokenize(text, lang) -> [str]. Routes on language."""

from tokenizer import chinese, japanese


def tokenize(text: str, lang: str) -> list[str]:
    if lang == "zh":
        return chinese.tokenize(text)
    elif lang == "ja":
        return japanese.tokenize(text)
    else:
        raise ValueError(f"Unsupported language: {lang}")