# Standing rules (from the owner)

- Commit as: `git -c user.name="aashaysocial27-maker" -c user.email="357406235+aashaysocial27-maker@users.noreply.github.com" commit`
- End every commit message with:
  ```
  Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
  Claude-Session: https://claude.ai/code/session_01QwPgkKSKKkg6Zyo9xzKgBj
  ```
- No model names or IDs in commits, code comments or anything pushed. No pull requests unless asked. Never commit secrets.
- Push straight to `main`, retrying network errors with backoff. Commit and push in small steps.
- Never ask for credentials in the session. Supabase uploads and Cloud Run deploys are the owner's steps: prepare
  bundles and give simple steps.
- Keep the owner's personal details out of anything sent to outside services.
- ExampleBank, its customers and all data here are invented; say so on the slides and in the playground.
- Other creators' screenshots are for inspiration only; never copy their content.

# This repo: Track 0 · Start Here (from AI to LLMs)

- One lesson, no levels, fully free. Code in `foundlab/`, notebook source `tools/nblabs/lesson00.py`, deck `deck/p00.py`
  (+ narration and visuals), playground `foundlab/playground.py` (Cloud Run service `aibl-start`, `deploy/cloudrun.sh`).
- No API key anywhere: everything is small numpy code that runs in seconds.
- Every code line in the notebook has a What/Why comment: `python tools/check_comments.py lesson00` must pass.
- Check before pushing: `python tools/build_notebooks.py && python tools/check_comments.py lesson00 && pytest -q &&
  LLMLAB_NO_LAUNCH=1 python tools/run_notebooks.py`.
