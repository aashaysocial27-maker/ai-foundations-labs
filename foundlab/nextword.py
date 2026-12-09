"""A language model in miniature: predict the next word from the words before it (an n-gram model).

It learns from 51 invented ExampleBank help-desk sentences by counting which word follows which. An LLM does the same
job, predicting the next token, with a neural network instead of a count table, billions of learned numbers, and
thousands of tokens of context instead of one, two or three words. The habits it shows here are the real ones:
fluent text, made one word at a time, that can be confidently wrong.
"""
from __future__ import annotations

import re
from collections import Counter, defaultdict

import numpy as np
import pandas as pd

CORPUS = """
we are sorry you were charged twice . we will refund the duplicate payment within three working days .
we are sorry for the trouble . the duplicate payment will be refunded to your account within three working days .
your refund was sent today . it will reach your account within three working days .
your refund was sent on monday . please allow three working days for it to reach your account .
your refund will reach your account within five working days .
the payment page timed out , so the payment was made twice . we will refund the second payment .
the payment failed but the money left your account . it will come back within five working days .
a failed payment is usually reversed within five working days .
if the money does not come back within five working days , please call us .
please share the transaction id so we can check the payment .
please share the date and the amount of the payment so we can check it .
we can see two payments of the same amount to the same merchant .
we can see one payment to the merchant and one refund from the merchant .
we have raised a dispute with the merchant . we will update you within seven days .
your card has been blocked for your safety . a new card will reach you within seven days .
your new card will reach you within seven working days .
your account balance is updated every night .
your statement is sent on the first day of every month .
the electricity bill was paid twice , so the second payment will be refunded .
the bill was paid twice because the page timed out .
we are sorry . the second payment has been refunded to your account .
thank you for waiting . the refund has been sent to your account .
thank you for telling us . we have checked the payment and it was made once .
we have checked your account and the payment was made twice .
we have checked your account and there is no duplicate payment .
the duplicate payment has been refunded . you will see it in your statement .
you will see the refund in your account within three working days .
you will receive an sms when the refund is sent .
you will receive an email when the dispute is closed .
please do not share your pin or your otp with anyone .
we will never ask for your pin or your otp .
if you did not make this payment , please block your card and call us .
please call us if you see a payment you did not make .
the merchant has sent the refund . it will reach your account within three working days .
the merchant says the payment was made once . we will check again .
we are checking the payment with the merchant . we will update you within seven days .
""".strip()


def sentences() -> list[list[str]]:
    return [["<s>"] + s.split() + ["</s>"] for s in re.split(r"(?<=\.)\s+", CORPUS) if s.strip()]


class NGram:
    """Next-word counts given the last `context` words (1 = bigram, 2 = trigram, ...)."""

    def __init__(self, context: int = 2):
        self.n = context
        self.counts: dict[tuple, Counter] = defaultdict(Counter)
        for s in sentences():
            s = ["<s>"] * (context - 1) + s
            for i in range(context, len(s)):
                self.counts[tuple(s[i - context:i])][s[i]] += 1

    def next_words(self, text: str, k: int = 6) -> pd.DataFrame:
        """The model's guesses for the next word, with probabilities. Empty if it never saw this context."""
        ctx = tuple((["<s>"] * self.n + text.lower().split())[-self.n:])
        c = self.counts.get(ctx, Counter())
        total = sum(c.values())
        return pd.DataFrame([{"next word": w, "probability": round(v / total, 2)} for w, v in c.most_common(k)])

    def generate(self, start: str = "", words: int = 25, temperature: float = 1.0, seed: int = 0) -> str:
        """Write by repeatedly picking a next word. Low temperature: always the likeliest; high: more surprising."""
        rng = np.random.default_rng(seed)
        out = start.lower().split()
        s = ["<s>"] * self.n + out
        for _ in range(words):
            c = self.counts.get(tuple(s[-self.n:]))
            if not c:
                break
            ws, ps = zip(*c.items())
            p = np.array(ps, float) ** (1 / max(temperature, 0.05))
            w = ws[int(rng.choice(len(ws), p=p / p.sum()))]
            if w == "</s>":
                break
            out.append(w); s.append(w)
        return re.sub(r" ([.,?!])", r"\1", " ".join(out))   # "today ." reads as "today."


def how_much_learned() -> pd.DataFrame:
    rows = []
    for n in (1, 2, 3):
        m = NGram(n)
        rows.append({"words of context": n, "contexts it learned": len(m.counts),
                     "counts it stores": sum(len(c) for c in m.counts.values())})
    return pd.DataFrame(rows)
