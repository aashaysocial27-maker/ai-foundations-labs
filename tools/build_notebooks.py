"""Build the notebook from its source.

    python tools/build_notebooks.py

Writes a learner version with ✏️ TODOs (notebooks/00_start_here.ipynb) and a solved version
(notebooks/solutions/00_start_here_solution.ipynb). A code cell given as code(solution, student) differs between the
two. Also writes docs/quizzes.md and docs/quiz_answers.md.
"""
import importlib
import sys
from pathlib import Path

import nbformat as nbf

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "nblabs"))
sys.path.insert(0, str(ROOT))

LESSONS = [p.stem for p in sorted((HERE / "nblabs").glob("lesson*.py"))]


def build(cells, solution: bool):
    nb = nbf.v4.new_notebook()
    nb.metadata = {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
                   "language_info": {"name": "python"}, "colab": {"provenance": []}}
    for n, c in enumerate(cells):
        if c[0] == "md":
            cell = nbf.v4.new_markdown_cell(c[1])
        else:
            cell = nbf.v4.new_code_cell(c[1] if (solution or c[2] is None) else c[2])
        cell.id = f"cell-{n:03d}"              # fixed IDs, so a rebuild is identical (CI checks this)
        nb.cells.append(cell)
    return nb


def main():
    nbdir = ROOT / "notebooks"
    (nbdir / "solutions").mkdir(parents=True, exist_ok=True)
    for name in LESSONS:
        p = importlib.import_module(name)
        nbf.write(build(p.CELLS, False), nbdir / f"{p.NAME}.ipynb")
        nbf.write(build(p.CELLS, True), nbdir / "solutions" / f"{p.NAME}_solution.ipynb")
    from foundlab import quiz
    docs = ROOT / "docs"
    docs.mkdir(exist_ok=True)
    (docs / "quizzes.md").write_text(quiz.markdown(False) + "\n", encoding="utf-8")
    (docs / "quiz_answers.md").write_text(quiz.markdown(True) + "\n", encoding="utf-8")
    print("Built", 2 * len(LESSONS), "notebooks in", nbdir, "and docs/quizzes.md")


if __name__ == "__main__":
    main()
