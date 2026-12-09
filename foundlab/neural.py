"""Deep learning in miniature: when a straight line isn't enough, add a layer of neurons.

ExampleBank flags card payments that are unusual for the customer. Two numbers per payment: the hour of day, and the
amount compared with what the customer usually spends. Normal payments sit in the middle (daytime, usual amounts);
unusual ones lie all around them: 3 a.m., or ten times the usual. No straight line separates a middle from a ring.
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def card_payments(n: int = 600, seed: int = 5) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    hour = rng.uniform(0, 24, n)
    ratio = np.exp(rng.uniform(np.log(0.1), np.log(12), n))        # 0.1× to 12× the usual amount
    d = np.sqrt(((hour - 14) / 8) ** 2 + (np.log(ratio) / 1.6) ** 2)
    unusual = (d + rng.normal(0, 0.12, n) > 1.25).astype(int)
    return pd.DataFrame({"hour": hour.round(2), "amount vs usual": ratio.round(2), "unusual": unusual})


def _x(df):
    return np.c_[(df["hour"].values - 12) / 7, np.log(df["amount vs usual"].values) / 1.5]


class Net:
    """Inputs → one hidden layer of `hidden` neurons (tanh) → one output (sigmoid). hidden=0: just a straight line."""

    def __init__(self, hidden: int, seed: int = 0):
        rng = np.random.default_rng(seed)
        self.hidden = hidden
        if hidden:
            self.W1 = rng.normal(0, 1.0, (2, hidden)); self.b1 = np.zeros(hidden)
            self.W2 = rng.normal(0, 1.0, hidden); self.b2 = 0.0
        else:
            self.W2 = np.zeros(2); self.b2 = 0.0

    def _forward(self, x):
        h = np.tanh(x @ self.W1 + self.b1) if self.hidden else x
        return h, 1 / (1 + np.exp(-np.clip(h @ self.W2 + self.b2, -30, 30)))

    def fit(self, df: pd.DataFrame, steps: int = 3000, lr: float = 0.5):
        x, y = _x(df), df["unusual"].values.astype(float)
        self.losses = []
        for _ in range(steps):
            h, p = self._forward(x)
            g = (p - y) / len(y)                        # how wrong, per payment
            self.losses.append(float(-np.mean(y * np.log(p + 1e-9) + (1 - y) * np.log(1 - p + 1e-9))))
            gW2, gb2 = h.T @ g, g.sum()
            if self.hidden:                            # backpropagation: pass the blame back through the layer
                gh = np.outer(g, self.W2) * (1 - h ** 2)
                self.W1 -= lr * x.T @ gh; self.b1 -= lr * gh.sum(0)
            self.W2 -= lr * gW2; self.b2 -= lr * gb2
        return self

    def prob(self, df: pd.DataFrame) -> np.ndarray:
        return self._forward(_x(df))[1]

    def accuracy(self, df: pd.DataFrame) -> float:
        return round(100 * float(np.mean((self.prob(df) >= 0.5) == df["unusual"].values)), 1)

    def grid(self, n: int = 60) -> pd.DataFrame:
        """The model's answer over the whole map, to draw what it learned."""
        hh, rr = np.meshgrid(np.linspace(0, 24, n), np.exp(np.linspace(np.log(0.1), np.log(12), n)))
        g = pd.DataFrame({"hour": hh.ravel(), "amount vs usual": rr.ravel()})
        g["p(unusual)"] = self.prob(g)
        return g


def compare(sizes=(0, 2, 4, 16)) -> pd.DataFrame:
    tr, te = card_payments(600, 5), card_payments(400, 9)
    rows = []
    for h in sizes:
        net = Net(h).fit(tr)
        rows.append({"hidden neurons": h, "what it can draw": "a straight line" if h == 0 else f"a curve built from {h} pieces",
                     "accuracy on new payments %": net.accuracy(te), "numbers it learned": 3 if h == 0 else 4 * h + 1})
    return pd.DataFrame(rows)
