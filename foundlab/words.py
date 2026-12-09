"""From words to numbers: tokens, then embeddings (meaning as a position).

A toy tokenizer and hand-made word vectors, small enough to read. Real models learn both from data: the tokenizer's
pieces from how often letter groups appear (byte-pair encoding), and the vectors, with hundreds or thousands of
numbers each, from reading enormous amounts of text.
"""
from __future__ import annotations

import re

import numpy as np
import pandas as pd

# The toy tokenizer's vocabulary: whole common words, and pieces of longer ones.
PIECES = sorted(set("""
i was we you your my me it is are am the a an to for of on in at and or not no yes can will be been have has
charge charged twice two payment payments pay paid refund refunds bill bills electricity money account bank
debit debited credit balance card upi please help why what when how did do does get back
un be liev able re fund ing ed ly ment ness pre post s es er est
to day yester morning night time ago hour minute
""".split()), key=len, reverse=True)


def tokens(text: str) -> list[str]:
    """Split text into tokens: longest known piece first; anything unknown, one character at a time."""
    out = []
    for word in re.findall(r"[\w\u0900-\u097F]+|[^\w\s]", text):   # words (Devanagari too) and single symbols
        w, first = word.lower(), True
        while w:
            piece = next((p for p in PIECES if w.startswith(p)), w[0])
            out.append(("" if first else "##") + piece)
            w, first = w[len(piece):], False
    return out


def count(text: str) -> dict:
    t = tokens(text)
    return {"characters": len(text), "words": len(text.split()), "tokens": len(t)}


# Hand-made embeddings. Each word gets a score on seven features of meaning (0 to 1). Learned ones are not
# readable like this; the idea, that similar meanings sit close together, is the same.
DIMS = ["money", "something went wrong", "time", "food", "travel", "feeling", "energy"]
_V = {
    "debit":       [0.9, 0.3, 0.0, 0.0, 0.0, 0.0, 0.0],
    "charge":      [0.9, 0.4, 0.0, 0.0, 0.0, 0.0, 0.0],
    "payment":     [0.9, 0.2, 0.0, 0.0, 0.0, 0.0, 0.0],
    "refund":      [0.9, 0.6, 0.0, 0.0, 0.0, 0.1, 0.0],
    "duplicate":   [0.6, 0.9, 0.0, 0.0, 0.0, 0.1, 0.0],
    "twice":       [0.3, 0.8, 0.2, 0.0, 0.0, 0.0, 0.0],
    "error":       [0.1, 1.0, 0.0, 0.0, 0.0, 0.1, 0.0],
    "timeout":     [0.1, 0.9, 0.4, 0.0, 0.0, 0.0, 0.0],
    "fraud":       [0.7, 1.0, 0.0, 0.0, 0.0, 0.3, 0.0],
    "bill":        [0.8, 0.1, 0.1, 0.0, 0.0, 0.0, 0.5],
    "electricity": [0.3, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0],
    "power":       [0.2, 0.1, 0.0, 0.0, 0.0, 0.0, 1.0],
    "fuel":        [0.4, 0.0, 0.0, 0.0, 0.6, 0.0, 0.7],
    "salary":      [1.0, 0.0, 0.2, 0.0, 0.0, 0.2, 0.0],
    "balance":     [1.0, 0.1, 0.0, 0.0, 0.0, 0.0, 0.0],
    "rupees":      [1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
    "today":       [0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0],
    "yesterday":   [0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0],
    "minute":      [0.0, 0.0, 0.9, 0.0, 0.0, 0.0, 0.0],
    "month":       [0.1, 0.0, 0.9, 0.0, 0.0, 0.0, 0.0],
    "coffee":      [0.2, 0.0, 0.0, 1.0, 0.0, 0.2, 0.1],
    "tea":         [0.1, 0.0, 0.0, 1.0, 0.0, 0.2, 0.0],
    "groceries":   [0.4, 0.0, 0.0, 0.9, 0.0, 0.0, 0.0],
    "lunch":       [0.2, 0.0, 0.2, 1.0, 0.0, 0.1, 0.0],
    "flight":      [0.4, 0.0, 0.1, 0.0, 1.0, 0.1, 0.0],
    "train":       [0.2, 0.0, 0.1, 0.0, 1.0, 0.0, 0.0],
    "holiday":     [0.2, 0.0, 0.2, 0.1, 0.9, 0.8, 0.0],
    "hotel":       [0.4, 0.0, 0.0, 0.2, 0.9, 0.2, 0.0],
    "happy":       [0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0],
    "angry":       [0.0, 0.5, 0.0, 0.0, 0.0, 1.0, 0.0],
    "worried":     [0.1, 0.5, 0.0, 0.0, 0.0, 1.0, 0.0],
    "thanks":      [0.0, 0.0, 0.0, 0.0, 0.0, 0.9, 0.0],
}
WORDS = list(_V)
VECTORS = {w: np.array(v) for w, v in _V.items()}


def cosine(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12))


def nearest(word: str, k: int = 5) -> pd.DataFrame:
    v = VECTORS[word]
    sims = sorted(((cosine(v, u), w) for w, u in VECTORS.items() if w != word), reverse=True)[:k]
    return pd.DataFrame([{"word": w, "similarity": round(s, 2)} for s, w in sims])


def table() -> pd.DataFrame:
    return pd.DataFrame(_V, index=DIMS).T


def map2d() -> pd.DataFrame:
    """Squash the seven numbers to two (PCA), to draw the words on a page. Close on the page ≈ close in meaning."""
    m = np.array(list(_V.values())); m = m - m.mean(0)
    _, _, vt = np.linalg.svd(m, full_matrices=False)
    xy = m @ vt[:2].T
    return pd.DataFrame({"word": WORDS, "x": xy[:, 0].round(3), "y": xy[:, 1].round(3)})
