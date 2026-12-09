"""Memorising vs understanding (overfitting): fit a curve to a few months of electricity bills.

ExampleBank's budgeting feature predicts a customer's next electricity bill from the month's average temperature.
Bills are high in hot months (air conditioning) and cold ones (heaters), low in between. Invented data.
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def _bill(t):
    return 1400 + 4.2 * (t - 22) ** 2


def months(seed: int = 3, n_train: int = 12, n_test: int = 60):
    """12 months to learn from, and 60 other months to check on."""
    rng = np.random.default_rng(seed)
    t_train = np.sort(rng.uniform(8, 40, n_train))
    t_test = np.sort(rng.uniform(t_train.min(), t_train.max(), n_test))   # new months, same range of weather
    noise = 140
    return (t_train, _bill(t_train) + rng.normal(0, noise, n_train),
            t_test, _bill(t_test) + rng.normal(0, noise, n_test))


def fit(degree: int, seed: int = 3) -> dict:
    """Fit a curve of the given wiggliness. Returns its error on the months it saw and on months it didn't."""
    t, y, tt, yt = months(seed)
    x, xt = (t - 24) / 16, (tt - 24) / 16          # scale to about -1..1 so high powers stay sane
    c = np.polynomial.polynomial.polyfit(x, y, degree)
    pred = lambda v: np.polynomial.polynomial.polyval(v, c)
    rmse = lambda a, b: float(np.sqrt(np.mean((a - b) ** 2)))
    grid = np.linspace(8, 40, 200)
    return {"degree": degree, "error on the 12 months it saw (₹)": round(rmse(pred(x), y)),
            "error on 60 new months (₹)": round(rmse(pred(xt), yt)),
            "curve": pd.DataFrame({"temperature °C": grid, "predicted bill ₹": pred((grid - 24) / 16)}),
            "train": pd.DataFrame({"temperature °C": t, "bill ₹": y}),
            "test": pd.DataFrame({"temperature °C": tt, "bill ₹": yt})}


def table(degrees=(1, 2, 4, 9, 11)) -> pd.DataFrame:
    rows = []
    for d in degrees:
        f = fit(d)
        rows.append({k: v for k, v in f.items() if not isinstance(v, pd.DataFrame)})
    return pd.DataFrame(rows)
