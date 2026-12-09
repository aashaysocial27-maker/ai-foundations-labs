"""Track 0: the facts the notebook, deck and playground rely on."""
import os

os.environ.setdefault("LLMLAB_NO_LAUNCH", "1")

import numpy as np  # noqa: E402

from foundlab import data, exercises as E, learn, neural, nextword, overfit, quiz, roadmap, rules, words  # noqa: E402


def test_data():
    tr, te = data.payments("train"), data.payments("test")
    assert len(tr) == 2000 and len(te) == 1000
    assert 0.2 < tr.duplicate.mean() < 0.35
    assert list(data.PEOPLE.person) == ["Asha", "Rahul", "Meera"] and list(data.PEOPLE.duplicate) == [1, 0, 1]


def test_rule_vs_model():
    te = data.payments("test")
    r = rules.score(rules.apply(te, 10, True), te.duplicate)
    m = learn.train()
    s = rules.score(m.predict(te), te.duplicate)
    assert r["recall %"] < 60 and r["false alarms"] > 100
    assert s["recall %"] > 90 and s["precision %"] > 90 and s["false alarms"] < 30
    p = m.prob(data.PEOPLE)
    assert p[0] > 0.9 and p[1] < 0.5 and p[2] > 0.9          # Asha, Rahul, Meera
    assert m.losses[-1] < m.losses[0] / 3


def test_learning_rate():
    assert abs(learn.descend(0.3).w.iloc[-1] - 3) < 0.01
    assert abs(learn.descend(0.05).w.iloc[-1] - 3) > 1
    assert learn.descend(1.05).loss.iloc[-1] > 100


def test_overfitting():
    t = overfit.table().set_index("degree")
    seen, new = t.columns
    assert t.loc[11, seen] < 1 and t.loc[11, new] > 5000
    assert t.loc[2, new] < t.loc[1, new] and t.loc[2, new] < t.loc[9, new]


def test_deep_learning():
    c = neural.compare().set_index("hidden neurons")["accuracy on new payments %"]
    assert c[0] < 70 and c[4] > 88 and c[16] > 88


def test_tokens_and_embeddings():
    assert words.count("मेरे खाते से दो बार पैसे कटे") == {"characters": 28, "words": 7, "tokens": 22}
    near = list(words.nearest("refund", 3).word)
    assert near == ["charge", "debit", "payment"]
    assert words.cosine(words.VECTORS["refund"], words.VECTORS["coffee"]) < 0.5


def test_next_word():
    assert len(nextword.sentences()) == 51
    assert nextword.NGram(2).generate("your refund", 14, 1.0, 0) == "your refund was sent today ."


def test_exercises_and_quiz():
    assert E.check_predict(E.reference_predict) and E.check_step(E.reference_step)
    assert E.check_cosine(E.reference_cosine)
    assert len(quiz.QUIZ) == 10 and quiz.check(quiz.answers()) == 10
    assert len(roadmap.tracks()) == 9 and len(roadmap.glossary()) == 28


def test_playground_builds():
    from foundlab import playground as P
    assert P.build_ui() is not None
    head, *_ = P.descend_view(1.05, 12)
    assert "blew up" in head
    assert np.isfinite(learn.sigmoid(np.array([-1000.0, 1000.0]))).all()
