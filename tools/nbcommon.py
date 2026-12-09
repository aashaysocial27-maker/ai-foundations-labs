"""Shared pieces for the notebook source."""
from __future__ import annotations

OWNER_REPO = "aashaysocial27-maker/ai-foundations-labs"
REPO_URL = f"https://github.com/{OWNER_REPO}.git"

SETUP = f'''# Setup: run this cell first. It finds (or downloads) the course code. No API key is needed anywhere in this lesson.

import os, sys, subprocess, pathlib   # What: Python's tools for files, folders and running commands. Why: the same setup must work in Colab and on a laptop.

REPO_URL = "{REPO_URL}"   # What: Where the course code lives. Why: Colab starts empty, so it needs to know where to fetch it.
KIT_URL = ""          # aibuilderlabs.in fills this in when you download the notebook from the site
# What: A download link for the course kit. Why: learners who get the notebook from the site download the code from there.

def _find_root():
    # What: Look for the course folder here or in any folder above. Why: on a laptop the notebook sits inside it.
    here = pathlib.Path.cwd()   # What: Start from the notebook's own folder. Why: the most likely place.
    for p in [here, *here.parents]:
        # What: Check this folder, then each one above it. Why: the notebook may be a folder or two down.
        if (p / "foundlab" / "__init__.py").exists():
            # What: The course folder is the one holding the foundlab code. Why: every copy of the course has it.
            return p

ROOT = _find_root()   # What: Find the course folder. Why: if it's already here, nothing needs downloading.
if ROOT is None:                                   # opened in Colab straight from GitHub or the site
    # What: Not found, so we're in Colab. Why: then the code must be fetched before anything else can run.
    ROOT = pathlib.Path("/content/ai-foundations-labs")   # What: A folder in Colab's workspace. Why: Colab keeps this session's files there.
    if not ROOT.exists() and KIT_URL:              # the course kit, from the link in this notebook
        # What: Download the kit from the site's link. Why: it always matches the notebook you downloaded.
        import io, urllib.request, zipfile   # What: Tools to download and unzip. Why: the kit is one zip file.
        zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(KIT_URL).read())).extractall(ROOT)
        # What: Download the kit and unzip it into the course folder. Why: one download brings all the code.
    elif not ROOT.exists():
        # What: No kit link: copy the code from GitHub instead. Why: so the notebook also works opened from GitHub.
        subprocess.run(["git", "clone", "--depth", "1", REPO_URL, str(ROOT)], check=True)
os.chdir(ROOT)   # What: Move into the course folder. Why: the code finds its files from there.
sys.path.insert(0, str(ROOT))   # What: Tell Python where the course code is. Why: so "from foundlab import ..." works.
if "google.colab" in sys.modules:
    # What: In Colab, install the packages the lesson needs. Why: Colab starts fresh every session.
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements.txt"], check=True)

import pandas as pd   # What: pandas, the table tool. Why: most results here are tables you compare at a glance.
pd.set_option("display.max_colwidth", 120)   # What: Show longer text in table cells. Why: explanations are easier to read whole.
pd.set_option("display.width", 200)   # What: Use the notebook's full width for tables. Why: fewer wrapped columns.
import matplotlib.pyplot as plt   # What: The plotting tool. Why: a picture shows learning, overfitting and word maps best.
print("Ready. Everything in this lesson runs on your computer (or Colab): no key, no cost.")
# What: Confirm the setup worked. Why: you know you can carry on.
'''


def md(text):
    return ("md", text.strip("\n"))


def code(solution, student=None):
    return ("code", solution.strip("\n"), None if student is None else student.strip("\n"))


def colab_badge(nb_name: str) -> str:
    url = f"https://colab.research.google.com/github/{OWNER_REPO}/blob/main/notebooks/{nb_name}.ipynb"
    return f"[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)]({url})"
