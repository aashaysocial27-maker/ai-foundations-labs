"""The lesson's quick check: ten questions. Answers with explanations: docs/quiz_answers.md."""
from __future__ import annotations

QUESTIONS = [
    ("Which is the right order, from the biggest idea to the most specific?",
     ["LLMs ⊃ deep learning ⊃ ML ⊃ AI", "AI ⊃ machine learning ⊃ deep learning ⊃ generative AI ⊃ LLMs",
      "ML ⊃ AI ⊃ LLMs ⊃ deep learning", "They are four names for the same thing"], "b",
     "Each circle sits inside the one before: every LLM is deep learning, every deep-learning model is ML, all ML is AI."),
    ("ExampleBank's rule flags Rahul's two ₹180 coffees as a duplicate. What does the learned model do differently?",
     ["Nothing, it copies the rule", "It learned from examples that food bought twice, with no error first, is usually "
      "on purpose", "It refuses to answer", "It asks Rahul"], "b",
     "The rule only knows what its writer put in it. The model learned the pattern from 2,000 labelled payments."),
    ("What is 'the loss' while a model trains?",
     ["Money lost to fraud", "One number saying how wrong the model's answers are on the training examples",
      "The data that gets deleted", "The model's size"], "b",
     "Training is: guess, measure the loss, nudge the weights downhill, repeat."),
    ("The learning rate is set too high. What happens?",
     ["It learns faster and better", "Each step overshoots the bottom, and the loss can grow instead of shrink",
      "Nothing changes", "It uses less memory"], "b", "1.05 on the bowl: the ball bounces out further every step."),
    ("A curve passes exactly through all 12 months it was shown, and misses new months by thousands. This is…",
     ["Underfitting", "Overfitting: it memorised the examples instead of learning the pattern",
      "A perfect model", "A bug in numpy"], "b",
     "That's why you always score a model on data it never saw: the test set. Track 5 is built on this."),
    ("Why can't a straight line tell normal card payments from unusual ones here?",
     ["It needs more data", "Normal payments sit in the middle and unusual ones all around them; one line can't "
      "draw a circle", "Lines are too slow", "The data is wrong"], "b",
     "A hidden layer of neurons lets the network bend its boundary: 63% → 92%."),
    ("What is a token?",
     ["A word, always", "A piece of text the model reads or writes: a word, part of a word, or a symbol",
      "A password", "One sentence"], "b",
     "'Unbelievable' is four toy tokens. Text in Hindi or Marathi often takes more tokens than English."),
    ("Two words have embeddings that point in almost the same direction. What does that say?",
     ["They're spelled alike", "They're used with similar meanings", "One is a typo", "Nothing"], "b",
     "'debit' sits next to 'charge' and far from 'holiday'. Track 2 searches by meaning this way."),
    ("At its core, what does an LLM do?",
     ["Looks answers up in a database", "Predicts the next token, again and again", "Searches the internet",
      "Runs rules written by experts"], "b",
     "Everything else (chat, code, summaries) is built on that one skill, learned at enormous scale."),
    ("The toy model writes 'your refund was sent today' for Asha. Why can't you trust it?",
     ["It's a toy", "It continues patterns from its training text; it has never seen Asha's account",
      "The temperature was 0", "It's correct"], "b",
     "Fluent isn't true. Give it the right facts (Track 2, RAG) and check it (Track 5, Evals)."),
]

SPREAD = "cabdbcadbc"   # the questions are written with b right; this spreads the right answers over a-d
QUIZ = []
for (_q, _opts, _ans, _why), _want in zip(QUESTIONS, SPREAD):
    _opts = list(_opts)
    _right = _opts.pop(ord(_ans) - 97)
    _opts.insert(ord(_want) - 97, _right)
    QUIZ.append((_q, _opts, _want, _why))


def show() -> None:
    print('Quick check: answer with letters, e.g. quiz.check("b a c ...")\n')
    for i, (q, opts, _, _) in enumerate(QUIZ, 1):
        print(f"{i}. {q}")
        for letter, o in zip("abcd", opts):
            print(f"   {letter}) {o}")
        print()


def answers() -> str:
    return " ".join(a for _, _, a, _ in QUIZ)


def check(given: str) -> int:
    g = given.replace(",", " ").split()
    if not g:
        print('Type your answers first, e.g. quiz.check("b a c")')
        return 0
    right = 0
    for i, (q, opts, ans, why) in enumerate(QUIZ):
        mine = g[i].lower() if i < len(g) else "-"
        ok = mine == ans
        right += ok
        print(f"{'✅' if ok else '❌'} {i + 1}. {'right' if ok else f'you said {mine}; the answer is {ans}) {opts[ord(ans) - 97]}'}"
              f"\n   {why}")
    print(f"\n{right}/{len(QUIZ)}")
    return right


def markdown(with_answers: bool) -> str:
    out = ["# Quick check: answers and explanations" if with_answers else "# Quick check", ""]
    for i, (q, opts, ans, why) in enumerate(QUIZ, 1):
        out.append(f"{i}. {q}")
        if with_answers:
            out += [f"   **{ans}) {opts[ord(ans) - 97]}**. {why}", ""]
        else:
            out += [f"   - {letter}) {o}" for letter, o in zip("abcd", opts)] + [""]
    return "\n".join(out)
