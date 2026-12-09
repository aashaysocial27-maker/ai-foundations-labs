"""Checkers for the lesson's three ✏️ exercises: instant feedback, and the reference answers for the solutions."""
from __future__ import annotations

import math

import numpy as np


def _shows(name, cases, fn, ref, tol=1e-6):
    ok = 0
    for args in cases:
        try:
            got = fn(*args)
        except NotImplementedError:
            print(f"✏️ {name} isn't written yet: replace the raise NotImplementedError line.")
            return False
        except Exception as e:  # noqa: BLE001
            print(f"✗ {name}{args}: {type(e).__name__}: {e}")
            continue
        want = ref(*args)
        if abs(float(got) - float(want)) <= tol:
            ok += 1
        else:
            print(f"✗ {name}{tuple(np.round(a, 3) if isinstance(a, np.ndarray) else a for a in args)}: got {got}, "
                  f"expected {round(float(want), 4)}")
    print(f"{'✓' if ok == len(cases) else '…'} {name}: {ok}/{len(cases)} right")
    return ok == len(cases)


def reference_predict(x, w, b):
    return 1 / (1 + math.exp(-(float(np.dot(x, w)) + b)))


def reference_step(w, lr):
    return w - lr * 2 * (w - 3)


def reference_cosine(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))


def check_predict(fn):
    cases = [(np.array([0.0, 0.0]), np.array([1.0, 1.0]), 0.0), (np.array([1.0, 2.0]), np.array([0.5, -1.0]), 0.2),
             (np.array([3.0, 1.0, 1.0]), np.array([1.0, 2.0, 2.0]), -1.0), (np.array([-4.0]), np.array([2.0]), 1.0)]
    return _shows("predict", cases, fn, reference_predict)


def check_step(fn):
    cases = [(-2.0, 0.1), (5.0, 0.25), (3.0, 0.3), (0.0, 1.05)]
    return _shows("step", cases, fn, reference_step)


def check_cosine(fn):
    cases = [([1, 0], [0, 1]), ([1, 2, 3], [2, 4, 6]), ([1, 0, 1], [0, 1, 1]), ([0.9, 0.3, 0.0], [0.2, 0.0, 1.0])]
    return _shows("cosine", cases, fn, reference_cosine)


ANSWER_KEY = {"predict": "sigmoid(x·w + b)", "step": "w − lr × 2 × (w − 3)", "cosine": "a·b / (|a| × |b|)"}
