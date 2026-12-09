"""Machine learning from scratch: a model that learns the duplicate rule from examples (logistic regression).

Every step is plain numpy so nothing is hidden: guess, measure the error (the loss), nudge every weight downhill,
repeat. The same loop, scaled up enormously, trains the LLMs of Track 1.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from . import data as D


def sigmoid(z):
    return 1 / (1 + np.exp(-np.clip(z, -30, 30)))


@dataclass
class Model:
    names: list
    mean: np.ndarray
    std: np.ndarray
    w: np.ndarray
    b: float
    losses: list = field(default_factory=list)

    def prob(self, df: pd.DataFrame) -> np.ndarray:
        x = (D.features(df).values - self.mean) / self.std
        return sigmoid(x @ self.w + self.b)

    def predict(self, df: pd.DataFrame, threshold: float = 0.5) -> np.ndarray:
        return self.prob(df) >= threshold

    def weights(self) -> pd.DataFrame:
        """What it learned: a positive weight pushes towards 'duplicate', a negative one away from it."""
        return (pd.DataFrame({"feature": self.names, "weight": np.round(self.w, 2)})
                .sort_values("weight", key=abs, ascending=False).reset_index(drop=True))


def log_loss(p, y) -> float:
    p = np.clip(p, 1e-9, 1 - 1e-9)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def train(df: pd.DataFrame | None = None, lr: float = 0.5, steps: int = 300) -> Model:
    """Gradient descent on the log loss. Returns the model, with the loss after every step."""
    df = D.payments("train") if df is None else df
    f = D.features(df)
    x, y = f.values, df.duplicate.values.astype(float)
    mean, std = x.mean(0), x.std(0) + 1e-9
    x = (x - mean) / std
    w, b, losses = np.zeros(x.shape[1]), 0.0, []
    for _ in range(steps):
        p = sigmoid(x @ w + b)
        losses.append(log_loss(p, y))
        w -= lr * x.T @ (p - y) / len(y)       # the gradient: how the loss changes with each weight
        b -= lr * float(np.mean(p - y))
    return Model(list(f.columns), mean, std, w, b, losses)


# ------------------------------------------------------------------ the ball rolling downhill
def bowl(w: float) -> float:
    """A one-weight loss: lowest (1.0) at w = 3. Real losses have billions of weights; the idea is the same."""
    return (w - 3) ** 2 + 1


def descend(lr: float, steps: int = 12, start: float = -2.0) -> pd.DataFrame:
    """Walk downhill: w ← w − lr × slope. Too small creeps; too big overshoots and can blow up."""
    w, rows = start, []
    for i in range(steps + 1):
        rows.append({"step": i, "w": round(w, 3), "loss": round(bowl(w), 3)})
        w = w - lr * 2 * (w - 3)
    return pd.DataFrame(rows)
