"""ExampleBank's payments: pairs of payments to the same merchant, and whether the second was a mistake (a duplicate).

ExampleBank, Asha and every payment here are invented for teaching. The patterns are the ones real duplicate-payment
teams see: a payment page times out, the customer presses Pay again, and the money goes twice.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

MERCHANTS = {  # merchant kind: (typical amount ₹, how often people genuinely pay it twice in a row)
    "electricity bill": (2340, 0.02),
    "phone bill": (599, 0.02),
    "insurance": (4800, 0.01),
    "groceries": (1450, 0.35),
    "coffee and snacks": (180, 0.55),
    "fuel": (2000, 0.25),
    "online shopping": (1299, 0.30),
}
BILLS = {"electricity bill", "phone bill", "insurance"}
FOOD = {"coffee and snacks", "groceries"}
COLUMNS = ["merchant", "amount", "previous_amount", "minutes_apart", "timeout_before", "duplicate"]


def _rows(n: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    kinds = list(MERCHANTS)
    weights = np.array([0.20, 0.12, 0.06, 0.18, 0.18, 0.12, 0.14])
    out = []
    for _ in range(n):
        k = kinds[rng.choice(len(kinds), p=weights)]
        typical, _ = MERCHANTS[k]
        bill = k in BILLS
        dup = rng.random() < (0.55 if bill else 0.12)
        prev = float(round(typical * rng.uniform(0.6, 1.5), -1 if typical > 500 else 0))
        if dup:  # the same payment again: mostly right after an error, sometimes much later, sometimes with a fee
            timeout = rng.random() < 0.8
            minutes = float(rng.choice([rng.uniform(0, 8), rng.uniform(8, 60)], p=[0.65, 0.35]))
            amount = prev if rng.random() < 0.75 else prev + float(rng.choice([2, 5, 10, 12]))
        else:    # a genuine second payment: another coffee, more fuel, next month's bill
            timeout = rng.random() < 0.05
            if bill:
                minutes = float(rng.uniform(20, 45) * 24 * 60)      # next month
                amount = float(round(prev * rng.uniform(0.85, 1.15), -1))
            else:
                minutes = float(rng.choice([rng.uniform(0, 10), rng.uniform(10, 600), rng.uniform(600, 5000)],
                                           p=[0.45, 0.35, 0.20]))
                amount = prev if rng.random() < (0.6 if k in FOOD else 0.3) else float(round(typical * rng.uniform(0.5, 1.6)))
        out.append((k, amount, prev, round(minutes, 1), int(timeout), int(dup)))
    return pd.DataFrame(out, columns=COLUMNS)


def payments(split: str = "train") -> pd.DataFrame:
    """2,000 training pairs or 1,000 test pairs. The test set is never used to build a rule or train a model."""
    return _rows(2000, 7) if split == "train" else _rows(1000, 11)


# Three people the lesson follows. Asha's is the story that runs through every track.
PEOPLE = pd.DataFrame([
    ("Asha", "electricity bill", 2340.0, 2340.0, 4.0, 1, 1,
     "The payment page timed out, she pressed Pay again: ₹2,340 left her account twice."),
    ("Rahul", "coffee and snacks", 180.0, 180.0, 1.0, 0, 0,
     "Two coffees, one for a friend, a minute apart. On purpose."),
    ("Meera", "electricity bill", 2352.0, 2340.0, 25.0, 1, 1,
     "Timed out; she paid again 25 minutes later and a ₹12 fee was added. Still a duplicate."),
], columns=["person", *COLUMNS, "what happened"])


def features(df: pd.DataFrame) -> pd.DataFrame:
    """What the model sees: numbers made from each pair. Choosing these is the person's job in classic ML."""
    return pd.DataFrame({
        "amount within 1%": ((df.amount - df.previous_amount).abs() <= 0.01 * df.previous_amount).astype(float),
        "minutes apart (log)": np.log1p(df.minutes_apart),
        "timeout before": df.timeout_before.astype(float),
        "is a bill": df.merchant.isin(BILLS).astype(float),
        "is food": df.merchant.isin(FOOD).astype(float),
    })
