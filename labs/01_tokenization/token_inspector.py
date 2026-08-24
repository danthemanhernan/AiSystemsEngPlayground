"""Tokenization lab.

This uses a tiny educational tokenizer so the lab works offline. Real systems use BPE/SentencePiece tokenizers.
Run:
    python labs/01_tokenization/token_inspector.py
"""
from collections import Counter

VOCAB = ["industrial", "ization", "AI", "systems", "engineer", "ing", "factory", " ", ".", ",", "cache", "KV", "token", "s"]

def greedy_tokenize(text: str):
    tokens = []
    i = 0
    vocab = sorted(VOCAB, key=len, reverse=True)
    while i < len(text):
        match = None
        for v in vocab:
            if text[i:i+len(v)].lower() == v.lower():
                match = text[i:i+len(v)]
                break
        if match is None:
            match = text[i]
        tokens.append(match)
        i += len(match)
    return tokens

examples = [
    "AI systems engineering.",
    "industrialization",
    "KV cache tokens",
    "factory AI engineer",
]

for e in examples:
    toks = greedy_tokenize(e)
    print(f"\nTEXT: {e}")
    print(f"TOKENS ({len(toks)}): {toks}")
    print("FREQ:", dict(Counter(toks)))
