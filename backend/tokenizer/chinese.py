"""jieba tokenizer for Chinese text."""

import jieba


def tokenize(text: str) -> list[str]:
    return [token for token in jieba.cut(text) if token.strip()]