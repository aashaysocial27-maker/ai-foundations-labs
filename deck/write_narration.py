# What: write the Track 0 narration (full + simple) as site JSON. Why: the slide player reads these.
# Use: python deck/write_narration.py [site root]
import json, os, sys  # What: stdlib only.
sys.path.insert(0, os.path.dirname(__file__))  # Why: import sibling narration modules.
from narration_p00_full import FULL  # What: full narration dict.
from narration_p00_simple import SIMPLE  # What: simple narration dict.
site = sys.argv[1] if len(sys.argv) > 1 else "/home/user/aibuilderlabs-site"  # What: site root.
assert sorted(FULL) == sorted(SIMPLE) == list(range(1, 46))  # Why: one script per slide, both modes.
data = {"narration": {str(k): v for k, v in sorted(FULL.items())},
        "narration-simple": {str(k): {"say": s, "map": [list(p) for p in m]} for k, (s, m) in sorted(SIMPLE.items())}}
for sub, d in data.items():  # What: write both files.
    p = os.path.join(site, "content", sub, "start-start-here.json")  # What: output path (track start, level start-here).
    json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)  # What: write JSON.
    print(p, len(d))  # What: report.
