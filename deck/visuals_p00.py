"""Narrated animations for the Track 0 deck ("Explain simply" mode), written into the site's public/visuals/start/.

    python deck/visuals_p00.py /home/user/aibuilderlabs-site/public/visuals/start

Each animation belongs to one slide: p0-s<slide>.html. They use the site's shared Kit (rows of boxes + narrated steps).
"""
import html
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "aibuilderlabs-site/public/visuals/start")


def row(lab, items, arrows=False, cols=None):
    r = {"lab": lab, "items": [dict(zip(("id", "t", "s", "m"), it)) for it in items], "arrows": arrows}
    if cols:
        r["cols"] = cols
    return r


V = {
4: ("Circles inside circles", "Each idea is a more specific version of the one before",
    [row("From the biggest idea…", [("ai", "AI", "behave smartly"), ("ml", "Machine learning", "learn from examples"),
                                     ("dl", "Deep learning", "many layers")], arrows=True),
     row("…to the most specific", [("gen", "Generative AI", "make new things"), ("llm", "LLMs", "text, one token at a time")],
         arrows=True, cols=2)],
    [{"say": "Let's start with the biggest circle: AI. Any computer doing something we'd call smart. Even a few hand-written rules count. Yes, really.", "on": "ai", "hot": "ai"},
     {"say": "Inside it, machine learning. Here, nobody writes the rule. The computer learns it, from examples.", "on": "ml", "hot": "ml"},
     {"say": "Inside that, deep learning: many layers of simple little neurons, stacked up. Simple parts, clever whole.", "on": "dl", "hot": "dl"},
     {"say": "Inside that, generative AI. It doesn't just sort things. It makes new things: text, images, even sound.", "on": "gen", "hot": "gen"},
     {"say": "And the smallest circle of all: large language models. They write text, one token at a time. So every LLM is all five circles at once.", "on": "llm", "good": "llm",
      "set": {"knote": "Every LLM is all five at once. Most AI is not an LLM."}}]),
12: ("A rule meets three customers", "Same amount within 10 minutes = duplicate",
     [row("The rule", [("rule", "Same amount, ≤ 10 minutes", "written by a person")], cols=1),
      row("The customers", [("asha", "Asha", "₹2,340 twice · 4 min"), ("rahul", "Rahul", "₹180 twice · 1 min · coffee"),
                            ("meera", "Meera", "₹2,340 then ₹2,352 · 25 min")], cols=3)],
     [{"say": "First, the old way. A person writes the rule: the same amount, paid twice within ten minutes? That's a duplicate. Simple. What could go wrong?", "on": "rule", "hot": "rule"},
      {"say": "Asha: same amount, four minutes apart. Flagged. And rightly so. One point to the rule.", "on": "asha", "good": "asha"},
      {"say": "Rahul: two coffees, a minute apart. Flagged! But he really did want two coffees. A false alarm. Sorry, Rahul.", "on": "rahul", "bad": "rahul"},
      {"say": "Meera: twelve rupees more, twenty-five minutes later. The rule lets her through. But she was charged twice. The rule simply never thought of her.", "on": "meera", "bad": "meera",
       "set": {"knote": "A rule only knows what its writer thought of."}}]),
19: ("Rule vs learned model", "The same 1,000 payments neither has seen",
     [row("Duplicates caught (out of 278)", [("rc", "Rule", "137", 1), ("mc", "Model", "262", 1)], cols=2),
      row("False alarms", [("rf", "Rule", "121", 1), ("mf", "Model", "14", 1)], cols=2)],
     [{"say": "Now the scoreboard. Out of two hundred and seventy-eight real duplicates, the rule catches a hundred and thirty-seven. About half. Hmm.", "on": "rc", "meter": {"rc": 49}},
      {"say": "The learned model? Two hundred and sixty-two. Nearly all of them.", "on": "mc", "meter": {"mc": 94}, "good": "mc"},
      {"say": "And false alarms, on perfectly honest payments? The rule raises a hundred and twenty-one. Lots of annoyed Rahuls.", "on": "rf", "meter": {"rf": 100}, "bad": "rf"},
      {"say": "The model raises just fourteen. Same data, no hand-written rule. That's machine learning earning its keep.", "on": "mf", "meter": {"mf": 12}, "good": "mf",
       "set": {"knote": "Same data, same facts. The model weighed them from evidence."}}]),
24: ("The learning rate", "Twelve steps down the same bowl; the bottom is w = 3",
     [row("Step size", [("slow", "0.05", "too small"), ("ok", "0.3", "just right"), ("big", "1.05", "too big")], cols=3),
      row("Where the ball ends up", [("slowr", "w = 1.59", "still on the way", 1), ("okr", "w = 3.00", "at the bottom", 1),
                                     ("bigr", "w = −12.69", "flew off: loss 247", 1)], cols=3)],
     [{"say": "Picture a ball, rolling downhill to the lowest point. That's gradient descent. And the learning rate? It decides how big each step is.", "on": "slow ok big"},
      {"say": "Tiny steps first. After twelve of them, the ball has only reached one point six. Safe, but slow. Very slow.", "on": "slowr", "meter": {"slowr": 53}},
      {"say": "Now the right step size. It lands exactly on three: the bottom of the bowl. Perfect.", "on": "okr", "meter": {"okr": 100}, "good": "okr"},
      {"say": "And steps that are too big? Each one overshoots further than the last, and the whole thing blows up. Like a very enthusiastic toddler on a slide.", "on": "bigr", "meter": {"bigr": 100}, "bad": "bigr",
       "set": {"knote": "Too small wastes time. Too big never arrives."}}]),
26: ("Memorise or understand?", "Error on months it saw vs months it didn't",
     [row("A gentle curve (degree 2)", [("g1", "Months it saw", "off by ₹149", 1), ("g2", "New months", "off by ₹143", 1)], cols=2),
      row("A wiggly curve (degree 11)", [("w1", "Months it saw", "off by ₹0", 1), ("w2", "New months", "off by ₹17,434", 1)], cols=2)],
     [{"say": "Two curves, one test. A gentle curve is off by about a hundred and fifty rupees, on the months it learned from.", "on": "g1", "meter": {"g1": 9}},
      {"say": "And on new months? About the same. It learned the pattern. Good student.", "on": "g2", "meter": {"g2": 9}, "good": "g2"},
      {"say": "Now a very wiggly curve. It passes through every month it saw. Zero error! Impressive, right?", "on": "w1", "meter": {"w1": 0}},
      {"say": "But on new months, it's off by more than seventeen thousand rupees. It didn't learn. It memorised the answers. That's overfitting.", "on": "w2", "meter": {"w2": 100}, "bad": "w2",
       "set": {"knote": "Never grade a model on its own homework: use a test set."}}]),
30: ("From one neuron to a network", "Lines combine into curves",
     [row("Inputs", [("h", "Hour", ""), ("a", "Amount ÷ usual", "")], cols=2),
      row("Hidden layer", [("n1", "Neuron 1", "one line"), ("n2", "Neuron 2", "one line"), ("n3", "Neuron 3", "one line"),
                           ("n4", "Neuron 4", "one line")], cols=4),
      row("Output", [("o", "Normal or unusual?", "a curve")], cols=1)],
     [{"say": "Let's look inside a small network. Two numbers go in: the hour, and the amount, compared with the customer's usual.", "on": "h a"},
      {"say": "Each hidden neuron does three humble things: multiply, add, and squash. On its own, it can only draw a straight line.", "on": "n1 n2 n3 n4", "hot": "n1 n2 n3 n4"},
      {"say": "But the output combines those four straight lines, into a closed curve around the normal payments. Teamwork.", "on": "o", "good": "o"},
      {"say": "The result? A single straight line got sixty-three percent. This little network gets ninety-two. Stack more layers, and that's deep learning.", "set": {"knote": "Many layers stacked = deep learning."}}]),
34: ("Cutting text into tokens", "A model reads pieces, not words",
     [row("The sentence", [("s", "My money was taken twice", "")], cols=1),
      row("Tokens", [("t1", "my", ""), ("t2", "money", ""), ("t3", "was", ""), ("t4", "t", ""), ("t5", "##a", ""),
                     ("t6", "##k", ""), ("t7", "##e", ""), ("t8", "##n", ""), ("t9", "twice", "")], cols=9)],
     [{"say": "Here's a surprise: the model can't read letters. So first, the text is cut into pieces, from a fixed list.", "on": "s", "hot": "s"},
      {"say": "Common words are one piece each: my, money, was. Easy.", "on": "t1 t2 t3", "good": "t1 t2 t3"},
      {"say": "But 'taken' isn't in our small list. So it's chopped into five pieces. The two hash signs mean: glued to the piece before.", "on": "t4 t5 t6 t7 t8", "bad": "t4 t5 t6 t7 t8"},
      {"say": "'Twice' is one piece. So five words became nine tokens. And remember: you pay per token. Every piece counts.", "on": "t9", "good": "t9",
       "set": {"knote": "The same complaint in Hindi: 7 words, 22 tokens."}}]),
38: ("Guess the next word, again and again", "How every LLM writes",
     [row("The text so far", [("w0", "your refund", ""), ("w1", "was", "67%"), ("w2", "sent", ""), ("w3", "today", ""),
                              ("w4", ".", "end")], arrows=True),
      row("Other choices it had", [("alt", "will", "33% after 'your refund'")], cols=1)],
     [{"say": "Let's watch a model write. We start with 'your refund'. It looks at the words so far.", "on": "w0", "hot": "w0"},
      {"say": "In its training, 'was' came next most often: sixty-seven percent. 'Will' was the other choice. So: 'was'.", "on": "w1 alt", "hot": "w1"},
      {"say": "Add it, and guess again: 'sent'. Then 'today'. Then a full stop. One word at a time.", "on": "w2 w3 w4"},
      {"say": "A lovely, fluent sentence. But here's the catch: the model knows nothing about any refund. It wrote what was likely, not what is true. Keep that in mind for every track after this one.", "bad": "w3",
       "set": {"knote": "That's a hallucination, and why RAG exists."}}]),
}

OUT.mkdir(parents=True, exist_ok=True)
for n, (title, sub, rows, steps) in V.items():
    scene = json.dumps({"rows": rows, "steps": steps}, ensure_ascii=False)
    page = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,'
            'initial-scale=1"><link rel="stylesheet" href="../viz.css">\n'
            f'<title>{html.escape(title)}</title></head><body><div class="card"><h1>{html.escape(title)}</h1><div class="sub">'
            f'{html.escape(sub)}</div><div class="stage"></div></div>\n<script src="../viz.js"></script><script src="../kit.js">'
            f'</script><script>Kit.run({scene});</script></body></html>\n')
    (OUT / f"p0-s{n}.html").write_text(page, encoding="utf-8")
print("Wrote", len(V), "animations to", OUT, ":", sorted(V))
