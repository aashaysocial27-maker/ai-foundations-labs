# Track 0 · Start Here: from AI to LLMs

One lesson that connects the words everyone uses: **AI ⊃ machine learning ⊃ deep learning ⊃ generative AI ⊃ LLMs**.
You build a tiny version of each circle yourself, on one running example (ExampleBank, a made-up bank, spotting
duplicate payments), then see where each of the following tracks fits.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/aashaysocial27-maker/ai-foundations-labs/blob/main/notebooks/00_start_here.ipynb)

| Part | What you do | The idea |
|---|---|---|
| 1 | The map | The five circles |
| 2 | Meet John, Rahul and Meera | Labelled data |
| 3 | Write a rule | AI before learning |
| 4 | Let it learn | Machine learning: weights learned from examples |
| 5 | How it learns | Loss, gradient descent, learning rate |
| 6 | Memorise or understand? | Overfitting and the test set |
| 7 | Deep learning | Hidden layers draw curved boundaries |
| 8 | Words to numbers | Tokens and embeddings |
| 9 | Guess the next word | What an LLM does; hallucination |
| 10 | Where each track fits | Roadmap, glossary, quiz, playground |

No API key, no cost: everything is small numpy code that runs in seconds, in Colab or on a laptop.

- `notebooks/00_start_here.ipynb`: the lesson, with three ✏️ one-line exercises (solved version in `notebooks/solutions/`)
- `foundlab/playground.py`: the **Start Here Playground**, seven tabs with buttons instead of code
  (`python -c "from foundlab.playground import launch; launch()"`)
- `docs/quizzes.md`: the ten-question quick check (answers in `docs/quiz_answers.md`)

ExampleBank, its customers, payments and help-desk text are invented for teaching.

## Develop

```bash
pip install -r requirements-dev.txt
python tools/build_notebooks.py && python tools/check_comments.py lesson00 && pytest -q && LLMLAB_NO_LAUNCH=1 python tools/run_notebooks.py
```
