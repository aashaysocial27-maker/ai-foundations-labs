"""A rule a person writes: the classic, pre-ML way to catch a duplicate payment."""
from __future__ import annotations

import pandas as pd


def rule(row, minutes: float = 10, same_amount: bool = True) -> bool:
    """Flag the second payment if it went to the same merchant, for the same amount, within `minutes`."""
    amount_ok = row["amount"] == row["previous_amount"] if same_amount else True
    return bool(amount_ok and row["minutes_apart"] <= minutes)


def apply(df: pd.DataFrame, minutes: float = 10, same_amount: bool = True) -> pd.Series:
    return df.apply(lambda r: rule(r, minutes, same_amount), axis=1)


def score(flagged, truth) -> dict:
    """How good a detector is, in the words a bank's operations team uses."""
    flagged, truth = pd.Series(flagged).astype(bool).values, pd.Series(truth).astype(bool).values
    tp = int((flagged & truth).sum()); fp = int((flagged & ~truth).sum())
    fn = int((~flagged & truth).sum()); tn = int((~flagged & ~truth).sum())
    return {"caught (duplicates flagged)": tp, "missed duplicates": fn, "false alarms": fp, "left alone, rightly": tn,
            "accuracy %": round(100 * (tp + tn) / len(truth), 1),
            "precision %": round(100 * tp / max(tp + fp, 1), 1), "recall %": round(100 * tp / max(tp + fn, 1), 1)}
