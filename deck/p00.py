"""Track 0 deck: Start Here, from AI to LLMs (45 slides, A3 landscape).

    python deck/p00.py [output.pdf]

Every number on the slides is computed here from the foundlab code, so the deck, notebook and playground agree.
"""
from __future__ import annotations

import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "deck"))

import fdefw  # noqa: E402

fdefw.PHASES = [("The map", fdefw.NAVY), ("Data & rules", fdefw.BLUE), ("Machine learning", fdefw.TEAL),
                ("Deep learning", fdefw.PURPLE), ("Language & LLMs", fdefw.ROSE), ("Where next", fdefw.GREEN)]

from fdefw import (AMBER, BLUE, CW, GREEN, GREY, INK, LBLUE, LGREEN, LIGHT, LPURP, LRED, LTEAL, MX, NAVY, PH,  # noqa: E402
                   PHASES, PURPLE, PW, RED, ROSE, SOFT, TEAL, TOP, Deck, arrowc, big_number, bullets, card, codebox,
                   flow, hbars, image, note, para, pill, st, tbl)
from reportlab.lib import colors  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

from foundlab import data, learn, neural, nextword, overfit, roadmap, rules, words  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/output/AI_Foundations_Start_Here_Deck_A3.pdf"

# ------------------------------------------------------------------ numbers
TR, TE = data.payments("train"), data.payments("test")
DUP = round(100 * TR.duplicate.mean())
RULE = rules.score(rules.apply(TE, 10, True), TE.duplicate)
MODEL = learn.train(TR)
ML = rules.score(MODEL.predict(TE), TE.duplicate)
W = MODEL.weights()
PPROB = MODEL.prob(data.PEOPLE)
RFLAG = rules.apply(data.PEOPLE, 10, True)
DESC = {lr: learn.descend(lr, 12) for lr in (0.05, 0.3, 1.05)}
OV = overfit.table()
SEEN, NEW = OV.columns[1], OV.columns[2]
OVD = OV.set_index("degree")
NN = neural.compare()
NNA = NN.set_index("hidden neurons")["accuracy on new payments %"]
EN = "My money was taken twice from my account"
HI = "मेरे खाते से दो बार पैसे कटे"
CEN, CHI = words.count(EN), words.count(HI)
NEAR = words.nearest("refund", 5)
NG2 = nextword.NGram(2)
NEXT = NG2.next_words("your refund", 3)
GEN = {k: nextword.NGram(k).generate("your refund", 14, 1.0, 0) for k in (1, 2, 3)}
LEARNED = nextword.how_much_learned().set_index("words of context")
NSENT = len(nextword.sentences())

D = Deck(OUT, "Track 0 · Start Here: from AI to LLMs", "How AI, machine learning, deep learning and LLMs connect",
         "TRACK 0 · START HERE · FROM AI TO LLMS", "Track 0")
c = D.c
Y0 = TOP
half = (CW - 30) / 2
w3 = (CW - 40) / 3
w4 = (CW - 60) / 4
CIRC = [("AI", "Artificial intelligence", NAVY), ("ML", "Machine learning", BLUE), ("DL", "Deep learning", TEAL),
        ("Gen AI", "Generative AI", PURPLE), ("LLMs", "Large language models", ROSE)]


def hindi_img(text, size=44, color=(194, 24, 91)):
    """Devanagari needs shaping, which reportlab lacks: draw it with Pillow (raqm) and place the picture."""
    from PIL import ImageDraw, ImageFont
    f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf", size,
                           layout_engine=ImageFont.Layout.RAQM)
    x0, y0, x1, y1 = f.getbbox(text)
    im = Image.new("RGB", (x1 + 8, y1 + 12), "white")
    ImageDraw.Draw(im).text((4, 4), text, font=f, fill=color)
    return im


def fig_img(fig, dpi=170):
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=dpi, bbox_inches="tight"); plt.close(fig)
    buf.seek(0); return Image.open(buf).convert("RGB")


def axfig(w=7, h=4):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.spines[["top", "right"]].set_visible(False)
    return fig, ax


def circles(cx, cy, R, fs=17, labels=True, upto=5):
    """The five nested circles, drawn natively; the inner ones sit at the bottom like a target."""
    for i, (short, name, col) in enumerate(CIRC[:upto]):
        r = R * (1 - 0.18 * i)
        y = cy - (R - r)
        c.setFillColor(col); c.setFillAlpha(0.13 + 0.05 * i); c.circle(cx, y, r, fill=1, stroke=0)
        c.setFillAlpha(1); c.setStrokeColor(col); c.setLineWidth(2); c.circle(cx, y, r, fill=0, stroke=1)
        if labels:
            c.setFillColor(col); c.setFont("Sans-B", fs)
            c.drawCentredString(cx, y + r - fs * 1.6, name if i < 4 else "LLMs")


# ================================================================== 1 COVER
def cover():
    D.n = 1
    c.setFillColor(colors.HexColor("#0B1F36")); c.rect(0, 0, PW, PH, fill=1, stroke=0)
    cx, cy, R = PW * 0.76, PH * 0.47, PH * 0.33
    for i, (short, name, col) in enumerate(CIRC):
        r = R * (1 - 0.18 * i); y = cy - (R - r)
        c.setFillColor(colors.HexColor(["#13304F", "#16406A", "#155E63", "#3E2F63", "#6B1D45"][i]))
        c.circle(cx, y, r, fill=1, stroke=0)
        c.setFillColor(colors.white); c.setFont("Sans-B", 19)
        c.drawCentredString(cx, y + r - 34, name if i < 4 else "LLMs")
    c.setFillColor(AMBER); c.rect(MX + 20, PH * 0.68, 60, 6, fill=1, stroke=0)
    c.setFillColor(colors.white); c.setFont("Sans-B", 17)
    c.drawString(MX + 20, PH * 0.68 + 24, "TRACK 0 · START HERE · ONE LESSON, FREE")
    c.setFont("Sans-B", 60); c.drawString(MX + 20, PH * 0.68 - 76, "From AI to LLMs")
    c.setFont("Sans", 23); c.setFillColor(colors.HexColor("#C9D3DD"))
    for i, t in enumerate(["AI, machine learning, deep learning,", "generative AI and LLMs: what each one is,",
                           "how they fit inside each other,", "and where every track that follows fits."]):
        c.drawString(MX + 20, PH * 0.68 - 130 - 32 * i, t)
    bw = (PW * 0.55 - MX - 20 - 5 * 8) / 6
    for i, (s, col) in enumerate(PHASES):
        x = MX + 20 + i * (bw + 8)
        c.setFillColor(col); c.roundRect(x, 110, bw, 44, 8, fill=1, stroke=0)
        c.setFillColor(colors.white); c.setFont("Sans-B", 10); c.drawCentredString(x + bw / 2, 127, s)
        c.linkAbsolute("", "phase%d" % (i + 1), Rect=(x, 110, x + bw, 154), thickness=0)
    c.setFont("Sans", 13); c.setFillColor(colors.HexColor("#8FA7C0"))
    c.drawString(MX + 20, 66, "ExampleBank, its customers, payments and help-desk text are invented for teaching. "
                              "No API key needed: every number here comes from small code you can run.")
    c.bookmarkPage("cover"); c.addOutlineEntry("Cover", "cover", level=0)


cover()

# ================================================================== PART 1 · THE MAP
c = D.new("This lesson in one slide", 1, "One running example, five ideas, and the map for every track after this")
for i, (t, b, col) in enumerate([
        ("The question", "People say <b>AI</b>, <b>ML</b>, <b>deep learning</b>, <b>generative AI</b> and <b>LLM</b> "
         "as if they meant the same thing. They don't. They <b>fit inside each other</b>, and each adds one idea.", NAVY),
        ("The example", f"<b>ExampleBank</b> (made up) wants to spot customers charged twice. We try a hand-written "
         f"rule, then a model that learns from {len(TR):,} past payments, then a network, then words.", BLUE),
        ("What you leave with", "A picture of how the pieces connect, the 28 words everyone uses, and where each "
         "track (LLMs, RAG, agents, evals...) picks up the story.", GREEN)]):
    card(c, MX + i * (w3 + 20), Y0, w3, 200, t, b, col, fs=16)
y = Y0 - 250
c.setFillColor(NAVY); c.setFont("Sans-B", 19); c.drawString(MX, y, "The six parts")
bw = (CW - 5 * 14) / 6
for i, ((s, col), sub) in enumerate(zip(PHASES, ["five circles", "rules and data", "it learns the rule",
                                                  "layers that draw curves", "words, tokens, next word",
                                                  "the tracks after this"])):
    x = MX + i * (bw + 14)
    pill(c, x, y - 110, bw, 80, f"{i + 1}\n{s}", col, 16)
    para(c, sub, x, y - 122, bw, st(15, color=GREY, alignment=1))

c = D.new("Five words everyone mixes up", 1, "Each one is a smaller, more specific idea than the one before")
rows = [["Word", "In one line", "Example you've used"],
        ["Artificial intelligence (AI)", "A computer doing something we'd call smart: by rules or by learning",
         "A chess program, a spam filter, a route planner"],
        ["Machine learning (ML)", "AI that learns its rules from examples instead of being told them",
         "Your bank flagging an odd card payment"],
        ["Deep learning", "ML with many layers of simple 'neurons' that learn complicated patterns",
         "Face unlock, speech-to-text, photo search"],
        ["Generative AI", "Deep learning that makes new things: text, images, audio, code",
         "An image generator, a voice clone"],
        ["Large language model (LLM)", "Generative AI for text: trained to guess the next word (token)",
         "A chat assistant, a coding assistant"]]
tbl(c, rows, [CW * 0.25, CW * 0.45, CW * 0.30], MX, Y0, fs=16.5)
note(c, "simple", "Every LLM is generative AI, deep learning, machine learning and AI, all at once. But most AI in the "
     "world is <b>not</b> an LLM: fraud scores, recommendations and route planners are AI too.", MX, Y0 - 400, CW, fs=17)

c = D.new("The map: circles inside circles", 1, "AI ⊃ machine learning ⊃ deep learning ⊃ generative AI ⊃ LLMs")
circles(MX + 300, Y0 - 330, 300, fs=17)
x = MX + 660
for i, (short, name, col) in enumerate(CIRC):
    adds = ["the goal: behave smartly", "learn the rule from examples", "many layers learn their own features",
            "make new content, not just choose", "do it for text, one token at a time"][i]
    y = Y0 - 20 - i * 108
    c.setFillColor(col); c.roundRect(x, y - 84, 8, 84, 3, fill=1, stroke=0)
    para(c, f"<b>{name}</b>", x + 22, y - 4, CW - 680, st(19, color=col))
    para(c, f"adds: {adds}", x + 22, y - 38, CW - 680, st(16))

c = D.new("Each circle, at ExampleBank", 1, "One bank, five kinds of AI")
rows = [["Circle", "What it is", "At ExampleBank"]] + [[r[0], r[1], r[2]] for r in roadmap.circles().values]
tbl(c, rows, [CW * 0.2, CW * 0.4, CW * 0.4], MX, Y0, fs=16)
note(c, "why", "This lesson builds a tiny version of each row, in that order. By the end you'll have written the "
     "rule, trained the model, trained a small network, and built a (very small) language model.", MX, Y0 - 470, CW, fs=17)

c = D.new("How we got here", 1, "Seventy years, four big shifts")
steps = [("1950s–80s", "Rules", "People write the rules: 'expert systems', chess programs.", NAVY),
         ("1990s–2000s", "Learning", "Models learn from data: spam filters, credit scores, recommendations.", BLUE),
         ("2012", "Deep learning", "Big networks + GPUs + lots of data: computers learn to see and hear.", TEAL),
         ("2017", "Transformers", "A network design that reads a whole text at once: 'attention'.", PURPLE),
         ("2020s", "LLMs", "Transformers trained on huge amounts of text: chat assistants for everyone.", ROSE)]
bw = (CW - 4 * 24) / 5
for i, (yr, t, b, col) in enumerate(steps):
    x = MX + i * (bw + 24)
    pill(c, x, Y0 - 90, bw, 70, f"{yr}\n{t}", col, 17)
    if i < 4:
        arrowc(c, x + bw + 3, Y0 - 55, x + bw + 21, Y0 - 55, GREY, 2.4)
    para(c, b, x, Y0 - 110, bw, st(16))
note(c, "simple", "Each shift didn't replace the last one: banks still run rules, and still run classic ML. LLMs are "
     "the newest circle, not the only one.", MX, Y0 - 330, CW, fs=17)

c = D.new("Three myths to drop now", 1, "So the rest of the lesson lands")
for i, (t, b, col) in enumerate([
        ("'AI understands like a person'", "A model finds patterns in numbers. An LLM is very good at text that "
         "<b>sounds</b> right; whether it is right is a separate question (Part 5).", RED),
        ("'AI means LLMs'", "LLMs are the smallest circle. Most business AI is still rules and classic ML, and they "
         "often work better and cost far less for their job.", AMBER),
        ("'More data / bigger is always better'", "A model can memorise its examples and fail on new ones "
         "(overfitting, Part 3). Bigger also costs more to run.", PURPLE)]):
    card(c, MX + i * (w3 + 20), Y0, w3, 240, t, b, col, fs=16.5)
note(c, "interview", "If someone asks you 'what's the difference between AI, ML and an LLM?', draw the five circles and "
     "give one example per circle. That answer alone puts you ahead of most people.", MX, Y0 - 290, CW, fs=17)

# ================================================================== PART 2 · DATA & RULES
c = D.new("The problem: charged twice", 2, "ExampleBank's running example for the whole lesson")
para(c, "A payment page times out. The customer isn't sure it went through, and presses Pay again. Now the money "
     "has left twice. ExampleBank wants to <b>spot these duplicate payments automatically</b> and refund them before "
     "the customer has to call.", MX, Y0, half, st(19))
note(c, "watch", "The hard part: some second payments are <b>meant</b>. Two coffees, two train tickets, rent and a "
     "deposit. Flag those and you annoy honest customers; miss real duplicates and they lose money.",
     MX, Y0 - 190, half, fs=17)
big_number(c, MX + half + 30, Y0, half / 2 - 10, f"{len(TR):,}", "past payment pairs someone already checked")
big_number(c, MX + half + 30 + half / 2 + 10, Y0, half / 2 - 10, f"{DUP}%", "of them really were duplicates", RED)
big_number(c, MX + half + 30, Y0 - 140, half / 2 - 10, f"{len(TE):,}", "new pairs, kept aside to test on", TEAL)
big_number(c, MX + half + 30 + half / 2 + 10, Y0 - 140, half / 2 - 10, "3", "customers to keep in mind", PURPLE)

c = D.new("Meet Asha, Rahul and Meera", 2, "Every detector in this lesson gets tested on these three")
for i, (r, col) in enumerate(zip(data.PEOPLE.itertuples(), [RED, GREEN, RED])):
    verdict = "Charged twice by mistake" if r.duplicate else "Meant to pay twice"
    card(c, MX + i * (w3 + 20), Y0, w3, 300, f"{r.person}: {r.merchant}",
         f"₹{r.previous_amount:,.0f} then ₹{r.amount:,.0f}, <b>{r.minutes_apart:g} minutes apart</b>"
         f"{', after a timeout' if r.timeout_before else ''}.<br/><br/>{r._8}<br/><br/><b>{verdict}.</b>",
         col, fs=16.5)
note(c, "simple", "Asha is easy. Rahul looks like a duplicate but isn't. Meera is a duplicate that doesn't look like "
     "one: different amount, 25 minutes later. A good detector gets all three right.", MX, Y0 - 340, CW, fs=17)

c = D.new("Data: examples with the right answer", 2, "Machine learning learns from labelled data")
head = TR.head(6)
rows = [["merchant", "amount ₹", "previous ₹", "minutes apart", "timeout before", "duplicate?"]] + \
       [[r.merchant, f"{r.amount:,.0f}", f"{r.previous_amount:,.0f}", f"{r.minutes_apart:g}",
         "yes" if r.timeout_before else "no", "<b>yes</b>" if r.duplicate else "no"] for r in head.itertuples()]
tbl(c, rows, [CW * 0.22, CW * 0.13, CW * 0.13, CW * 0.16, CW * 0.16, CW * 0.2], MX, Y0, fs=16)
note(c, "simple", "Each row is one <b>example</b>. The first five columns are facts about it. The last column is the "
     "<b>label</b>: the right answer, which a person checked. Data with labels is called <b>labelled data</b>, and "
     "learning from it is <b>supervised learning</b>.", MX, Y0 - 330, CW, fs=17)

c = D.new("Two piles: train and test", 2, "Never mark a model on the examples it learned from")
pill(c, MX, Y0 - 150, half * 0.62, 130, f"{len(TR):,} pairs\nTRAIN: learn from these", BLUE, 20)
pill(c, MX + half * 0.68, Y0 - 150, half * 0.32, 130, f"{len(TE):,} pairs\nTEST", TEAL, 20)
para(c, "Like an exam: you revise from the textbook (train) and are tested on questions you haven't seen (test). "
     "If the exam used the textbook's own questions, a student who memorised it would look brilliant.",
     MX, Y0 - 180, half, st(18))
note(c, "why", "Every number in this lesson is measured on the <b>test</b> pile. Part 3 shows what goes wrong when "
     "you don't (overfitting), and Track 5 (Evals) is built on this one idea.", MX + half + 30, Y0, half, fs=17)

c = D.new("Write a rule", 2, "The oldest kind of AI: a person decides")
codebox(c, """def is_duplicate(pair):
    # a sensible rule a person might write
    return (pair.amount == pair.previous_amount
            and pair.minutes_apart <= 10)""", MX, Y0, half, fs=17, title="The rule")
para(c, "Clear, fast, easy to explain to an auditor. Nothing to train. For many jobs a rule is the right answer, "
     "and you should always try one first: it's the <b>baseline</b> anything smarter must beat.",
     MX, Y0 - 180, half, st(18))
rows = [["Customer", "The rule says", "Right?"]]
for r, f in zip(data.PEOPLE.itertuples(), RFLAG):
    rows.append([r.person, "duplicate" if f else "fine", "✓" if bool(f) == bool(r.duplicate) else "✗ wrong"])
tbl(c, rows, [half * 0.3, half * 0.4, half * 0.3], MX + half + 30, Y0, fs=18)
note(c, "watch", "Rahul's coffees are flagged; Meera's real duplicate is missed (₹12 different, 25 minutes later).",
     MX + half + 30, Y0 - 200, half, fs=17)

c = D.new("How the rule scores on 1,000 new payments", 2, "Four numbers tell you everything")
for i, (k, lab, col) in enumerate([("caught (duplicates flagged)", "duplicates caught", GREEN),
                                   ("missed duplicates", "duplicates missed", RED),
                                   ("false alarms", "honest payments flagged", AMBER),
                                   ("left alone, rightly", "honest payments left alone", BLUE)]):
    big_number(c, MX + i * (w4 + 20), Y0, w4, f"{RULE[k]}", lab, col)
para(c, f"<b>Recall {RULE['recall %']}%</b>: of the real duplicates, it caught about half.  "
     f"<b>Precision {RULE['precision %']}%</b>: of what it flagged, about half were real.",
     MX, Y0 - 150, CW, st(20))
note(c, "simple", "A rule only knows what its writer thought of. Real duplicates that come a bit later, or for a "
     "slightly different amount, slip straight past it.", MX, Y0 - 210, CW, fs=17)

c = D.new("Precision and recall, in simple words", 2, "The two numbers every AI system is judged on")
card(c, MX, Y0, half, 230, "Precision: when it shouts, is it right?",
     "Of everything it <b>flagged</b>, how much was really a duplicate. Low precision = lots of false alarms = "
     "annoyed customers and wasted staff time.", BLUE, fs=17)
card(c, MX + half + 30, Y0, half, 230, "Recall: does it find them all?",
     "Of all the <b>real</b> duplicates, how many it caught. Low recall = customers quietly losing money.",
     TEAL, fs=17)
note(c, "decision", "You can almost always trade one for the other: flag everything and recall is 100% (precision "
     "awful); flag nothing and there are no false alarms (recall 0). Which matters more is a <b>business</b> "
     "decision, not a technical one.", MX, Y0 - 270, CW, fs=17)

c = D.new("Why rules run out", 2, "And why machine learning exists")
bullets(c, ["Add <i>'unless it's food'</i>: Rahul is fixed, but two genuine grocery top-ups now slip through.",
            "Add <i>'within 1% if there was a timeout'</i>: Meera is caught, but what about 2% and 40 minutes?",
            "Every new rule fixes one case and breaks another. After 50 rules nobody knows why it decided anything.",
            "And the patterns change: new merchants, new payment apps, new ways to fail."], MX, Y0, CW, st(19), gap=16)
note(c, "why", "<b>Machine learning</b> flips the job: instead of writing the rule, you give the computer thousands "
     "of examples with the right answer, and it finds the rule itself.", MX, Y0 - 290, CW, fs=18)

# ================================================================== PART 3 · MACHINE LEARNING
c = D.new("Machine learning: the computer finds the rule", 3, "Same data, different job for the person")
flow(c, MX, Y0 - 100, CW * 0.48, 80, [("Rules", NAVY), ("+ data", BLUE), ("→ answers", GREY)], gap=40, fs=18)
para(c, "<b>Classic programming:</b> you write the rules.", MX, Y0 - 120, CW * 0.48, st(17))
flow(c, MX + CW * 0.52, Y0 - 100, CW * 0.48, 80, [("Data", BLUE), ("+ answers", TEAL), ("→ rules", GREEN)], gap=40,
     fs=18)
para(c, "<b>Machine learning:</b> it finds the rules (the <b>model</b>).", MX + CW * 0.52, Y0 - 120, CW * 0.48, st(17))
note(c, "simple", "<b>Training</b> = finding the rule from examples (slow, done once). <b>Inference</b> = using the "
     "rule on a new case (fast, done millions of times). Every model, including every LLM, has these two phases.",
     MX, Y0 - 200, CW, fs=18)

c = D.new("Features: the facts a model can use", 3, "A model only sees numbers, so we describe each pair in numbers")
rows = [["Feature", "What it says", "As a number"],
        ["amount within 1%", "the two amounts are (almost) the same", "1 or 0"],
        ["minutes apart", "how long between the two payments", "a number (on a log scale)"],
        ["timeout before", "the first payment page timed out", "1 or 0"],
        ["is a bill", "electricity, phone, rent...", "1 or 0"],
        ["is food", "coffee, groceries, delivery", "1 or 0"]]
tbl(c, rows, [CW * 0.25, CW * 0.45, CW * 0.3], MX, Y0, fs=17)
note(c, "fde", "Choosing features used to be most of the work in ML. Part 4 shows deep learning's big trick: it "
     "learns its own features from raw data.", MX, Y0 - 330, CW, fs=17)

c = D.new("Weights: what the model learned", 3, "One number per feature: how much it pushes towards 'duplicate'")
hbars(c, MX, Y0 - 10, half + 80, [(r.feature, abs(r.weight), GREEN if r.weight > 0 else RED,
                                   f"{r.weight:+.2f}") for r in W.itertuples()], fs=17, bh=40, gap=22, labw=240)
note(c, "simple", "Green pushes towards 'duplicate', red pushes away. <b>Nobody typed these numbers.</b> The model "
     f"found them in {len(TR):,} examples: <i>minutes apart matters most; bills and timeouts matter; food "
     "counts against</i>. Each weight is a <b>parameter</b>.", MX + half + 110, Y0, half - 80, fs=17)

c = D.new("Rule vs model, on the same 1,000 new payments", 3, "The race is fair: neither has seen these")
rows = [["", "Hand-written rule", "Learned model"],
        ["Duplicates caught", RULE["caught (duplicates flagged)"], ML["caught (duplicates flagged)"]],
        ["Duplicates missed", RULE["missed duplicates"], ML["missed duplicates"]],
        ["False alarms", RULE["false alarms"], ML["false alarms"]],
        ["Recall", f"{RULE['recall %']}%", f"<b>{ML['recall %']}%</b>"],
        ["Precision", f"{RULE['precision %']}%", f"<b>{ML['precision %']}%</b>"]]
tbl(c, rows, [CW * 0.3, CW * 0.25, CW * 0.25], MX, Y0, fs=18)
note(c, "numbers", f"Recall goes from {RULE['recall %']}% to {ML['recall %']}%, false alarms from "
     f"{RULE['false alarms']} to {ML['false alarms']}. Same data, same features: the difference is that the model "
     "weighed them from evidence.", MX, Y0 - 300, CW * 0.8, fs=17)

c = D.new("And our three customers?", 3, "The model's chance that each is a duplicate")
for i, (r, p) in enumerate(zip(data.PEOPLE.itertuples(), PPROB)):
    ok = (p > 0.5) == bool(r.duplicate)
    big_number(c, MX + i * (w3 + 20), Y0, w3, f"{p:.0%}", f"<b>{r.person}</b>: "
               f"{'really a duplicate' if r.duplicate else 'meant to pay twice'} {'✓' if ok else '✗'}",
               RED if p > 0.5 else GREEN, fs=48)
note(c, "simple", "Asha and Meera high, Rahul low: all three right. The model doesn't say yes or no; it gives a "
     "<b>probability</b>, and we pick a line (here 50%) above which we act.", MX, Y0 - 160, CW, fs=17)

c = D.new("From features to a probability", 3, "Multiply, add, squash: the whole prediction step")
codebox(c, """z = (feature1 × weight1) + (feature2 × weight2) + ... + bias
chance = sigmoid(z) = 1 / (1 + e^(−z))""", MX, Y0, CW, fs=19, title="The model, in two lines")
fig, ax = axfig(6, 3)
z = np.linspace(-8, 8, 200); ax.plot(z, 1 / (1 + np.exp(-z)), color="#1F6FB2", lw=3)
ax.axhline(0.5, ls="--", color="#999"); ax.set_xlabel("z (the total)"); ax.set_ylabel("chance it's a duplicate")
image(c, fig_img(fig), MX, Y0 - 140, w=half)
note(c, "simple", "The <b>sigmoid</b> squashes any total into 0–1: very negative → nearly 0, very positive → "
     "nearly 1. This is <b>logistic regression</b>, the workhorse of classic ML. In the notebook you write this "
     "line yourself (✏️).", MX + half + 30, Y0 - 150, half, fs=17)

c = D.new("Loss: one number for 'how wrong'", 3, "Training is making this number small")
fig, ax = axfig(6.5, 3.4)
ax.plot(MODEL.losses, color="#1F6FB2", lw=2.5); ax.set_xlabel("training step"); ax.set_ylabel("loss (how wrong)")
image(c, fig_img(fig), MX, Y0, w=half + 40)
bullets(c, ["Start with every weight at 0: the model guesses 50% for everything.",
            "<b>Loss</b> = how far its guesses are from the right answers, averaged over all examples.",
            f"Each step nudges the weights to shrink it: {MODEL.losses[0]:.2f} → {MODEL.losses[-1]:.2f} in "
            f"{len(MODEL.losses)} steps.",
            "Fast at first, then it flattens: there's little left to learn."], MX + half + 70, Y0, half - 70,
        st(17), gap=12)

c = D.new("Gradient descent: a ball rolling downhill", 3, "How every model, LLMs included, finds its weights")
fig, ax = axfig(6.4, 3.6)
wv = np.linspace(-6, 12, 200); ax.plot(wv, learn.bowl(wv), color="#94a3b8", lw=2)
p = DESC[0.3]; ax.plot(p.w, p.loss, "o-", color="#B83A3A", ms=6); ax.set_ylim(0, 100)
ax.set_xlabel("the weight w"); ax.set_ylabel("loss")
image(c, fig_img(fig), MX, Y0, w=half + 40)
bullets(c, ["The curve is the loss for each value of a weight. The bottom is the best weight.",
            "At each step, look at the <b>slope</b> under the ball, and step downhill.",
            "Repeat until it stops moving. That's <b>gradient descent</b>.",
            "A real model has thousands (or billions) of weights: the same idea, in many directions at once."],
        MX + half + 70, Y0, half - 70, st(17), gap=12)

c = D.new("The learning rate: how big each step is", 3, "Twelve steps down the same bowl, three step sizes")
for i, (lr, lab, col) in enumerate([(0.05, "too small: still on the way", AMBER), (0.3, "just right: at the bottom", GREEN),
                                    (1.05, "too big: it blew up", RED)]):
    p = DESC[lr]
    big_number(c, MX + i * (w3 + 20), Y0, w3, f"w = {p.w.iloc[-1]:.2f}", f"learning rate <b>{lr}</b>: {lab} "
               f"(loss {p.loss.iloc[-1]:.1f}; best is w = 3, loss = 1)", col, fs=40)
note(c, "simple", "Too small and training takes forever (and costs a fortune in GPU time). Too big and every step "
     "overshoots further than the last. Picking the learning rate is one of the first things anyone tunes.",
     MX, Y0 - 150, CW, fs=17)

c = D.new("Memorise or understand? Overfitting", 3, "Guess a month's electricity bill from the temperature")
f2, f11 = overfit.fit(2), overfit.fit(11)
fig, axes = plt.subplots(1, 2, figsize=(11, 3.6), sharey=True)
for ax, f, t in ((axes[0], f2, "a gentle curve (degree 2)"), (axes[1], f11, "a wiggly curve (degree 11)")):
    ax.scatter(f["test"]["temperature °C"], f["test"]["bill ₹"], s=10, c="#94a3b8", label="60 new months")
    ax.scatter(f["train"]["temperature °C"], f["train"]["bill ₹"], s=30, c="#1F6FB2", label="12 months it saw")
    ax.plot(f["curve"]["temperature °C"], f["curve"]["predicted bill ₹"].clip(0, 6000), c="#B83A3A")
    ax.set_title(t); ax.set_ylim(0, 4500); ax.set_xlabel("average temperature (°C)")
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("bill ₹"); axes[0].legend(fontsize=8, frameon=False)
image(c, fig_img(fig), MX, Y0, w=CW * 0.72)
note(c, "simple", "The wiggly curve passes through <b>every</b> month it saw, and is wildly wrong on new months. It "
     "memorised the noise instead of learning the pattern. That's <b>overfitting</b>.", MX + CW * 0.74, Y0,
     CW * 0.26, fs=16)

c = D.new("The numbers: seen months vs new months", 3, "Where the two errors split apart, the model is memorising")
rows = [["Wiggliness (degree)", "Error on the 12 months it saw", "Error on 60 new months", "Verdict"]]
for r in OV.itertuples():
    s, n = r[2], r[3]
    v = "too simple" if r.degree == 1 else "just right" if r.degree == 2 else "memorising" if n > 2 * s else "ok"
    rows.append([r.degree, f"₹{s:,}", f"₹{n:,}", v])
tbl(c, rows, [CW * 0.2, CW * 0.27, CW * 0.27, CW * 0.2], MX, Y0, fs=17,
    colours={2: LGREEN, 5: LRED})
note(c, "why", "This is why we kept 1,000 payments aside. A model that's perfect on its training data tells you "
     "nothing. Only the test set does. <b>Never grade a model on its own homework</b>: you'll hear it again in "
     "Track 5.", MX, Y0 - 330, CW, fs=17)

c = D.new("Three ways machines learn", 3, "This lesson used the first; LLMs use all three")
for i, (t, b, col) in enumerate([
        ("Supervised", "Examples <b>with</b> the right answer. Our duplicate detector. Also: spam filters, credit "
         "scores, and the 'fine-tuning' of LLMs on good answers.", BLUE),
        ("Unsupervised / self-supervised", "No labels: find structure in the data itself. An LLM's pre-training "
         "is self-supervised: the 'answer' is simply the next word of real text.", TEAL),
        ("Reinforcement", "Learn by trying and getting a reward. Games, robots, and the step that teaches a chat "
         "assistant which answers people prefer.", PURPLE)]):
    card(c, MX + i * (w3 + 20), Y0, w3, 250, t, b, col, fs=16.5)

# ================================================================== PART 4 · DEEP LEARNING
c = D.new("When a straight line is not enough", 4, "Card payments: hour of the day vs size compared with usual")
cards = neural.card_payments()
fig, ax = axfig(6.6, 4.2)
for lab, col, mk in ((0, "#2E8B57", "o"), (1, "#B83A3A", "x")):
    s = cards[cards.unusual == lab]
    ax.scatter(s.hour, s["amount vs usual"], s=10, c=col, marker=mk, label="normal" if lab == 0 else "unusual")
ax.set_yscale("log"); ax.set_xlabel("hour of the day"); ax.set_ylabel("amount ÷ the customer's usual")
ax.legend(fontsize=9, markerscale=2)
image(c, fig_img(fig), MX, Y0, w=half + 40)
note(c, "simple", "Normal payments sit in the middle; unusual ones are all round the edge: too late, too early, too "
     "big, too small. <b>No straight line</b> can separate them, and our model from Part 3 can only draw straight "
     f"lines: it gets {NNA[0]:.0f}%, barely better than guessing (50%).", MX + half + 70, Y0, half - 70, fs=17)

c = D.new("A neuron: the model you already know", 4, "Deep learning is built from the thing you just trained")
pts = [(MX + 60, Y0 - 80 - i * 90) for i in range(3)]
for (x, y), t in zip(pts, ["hour", "amount", "…"]):
    pill(c, x, y - 25, 120, 50, t, BLUE, 17)
    arrowc(c, x + 124, y, MX + 380, Y0 - 170, GREY, 2)
c.setFillColor(TEAL); c.circle(MX + 430, Y0 - 170, 50, fill=1, stroke=0)
c.setFillColor(colors.white); c.setFont("Sans-B", 18); c.drawCentredString(MX + 430, Y0 - 176, "Σ → f")
arrowc(c, MX + 484, Y0 - 170, MX + 560, Y0 - 170, GREY, 2.4)
pill(c, MX + 566, Y0 - 200, 130, 60, "output", GREEN, 17)
note(c, "simple", "A <b>neuron</b> multiplies each input by a weight, adds them up, and squashes the total (like the "
     "sigmoid). That's exactly our duplicate model. One neuron = one straight line.", MX + 740, Y0, CW - 740, fs=17)

c = D.new("Layers: a neural network", 4, "Put neurons side by side, and stack the layers")
xs = [MX + 80, MX + 340, MX + 600]
layers = [2, 4, 1]
pos = []
for li, (x, n) in enumerate(zip(xs, layers)):
    col = [BLUE, PURPLE, GREEN][li]
    ys = [Y0 - 200 + (j - (n - 1) / 2) * 90 for j in range(n)]
    pos.append([(x, y) for y in ys])
    for y in ys:
        c.setFillColor(col); c.circle(x, y, 26, fill=1, stroke=0)
for a, b in zip(pos, pos[1:]):
    for (x1, y1) in a:
        for (x2, y2) in b:
            c.setStrokeColor(colors.HexColor("#B8C4D0")); c.setLineWidth(1.4); c.line(x1 + 26, y1, x2 - 26, y2)
for x, t in zip(xs, ["inputs", "hidden layer", "output"]):
    c.setFillColor(INK); c.setFont("Sans-B", 16); c.drawCentredString(x, Y0 - 400, t)
note(c, "simple", "Each hidden neuron draws its own straight line; the output combines them into a <b>curve</b>. "
     "Training is the same loss and gradient descent as before (the algorithm that sends the error back through "
     "the layers is called <b>backpropagation</b>). Many layers stacked = <b>deep</b> learning.",
     MX + 720, Y0, CW - 720, fs=17)

c = D.new("More neurons, more shapes", 4, "The same 600 payments, networks of different sizes")
rows = [["Hidden neurons", "What it can draw", "Right on new payments", "Weights it learned"]] + \
       [[r[0], r[1], f"{r[2]:.0f}%", r[3]] for r in NN.values]
tbl(c, rows, [CW * 0.18, CW * 0.32, CW * 0.25, CW * 0.2], MX, Y0, fs=17, colours={3: LGREEN})
cn = neural.Net(4).fit(cards); g = cn.grid(80)
fig, ax = axfig(5.4, 3.4)
ax.contourf(g["hour"].values.reshape(80, 80), g["amount vs usual"].values.reshape(80, 80),
            g["p(unusual)"].values.reshape(80, 80), levels=[0, 0.5, 1], colors=["#dcfce7", "#fee2e2"])
ax.scatter(cards.hour, cards["amount vs usual"], c=cards.unusual.map({0: "#2E8B57", 1: "#B83A3A"}), s=4)
ax.set_yscale("log"); ax.set_title("4 hidden neurons: green = it says normal", fontsize=10)
image(c, fig_img(fig), MX, Y0 - 250, h=PH - 250 - (PH - Y0) - 100 - 60)
note(c, "numbers", f"0 neurons (a straight line): {NNA[0]:.0f}%. 4 neurons: {NNA[4]:.0f}%. 16 neurons: "
     f"{NNA[16]:.0f}%: more weights don't always help. Big enough for the pattern is the goal, not as big as "
     "possible.", MX + half + 30, Y0 - 250, half, fs=17)

c = D.new("Deep learning is everywhere, and why it took off", 4, "The same idea with millions or billions of neurons")
for i, (t, b, col) in enumerate([("Seeing", "Face unlock, cheque scanning, medical images.", BLUE),
                                 ("Hearing", "Speech-to-text, voice assistants, call transcripts.", TEAL),
                                 ("Translating", "Hindi ↔ English, Marathi ↔ English, in real time.", PURPLE),
                                 ("Writing", "LLMs: the rest of this lesson.", ROSE)]):
    card(c, MX + i * (w4 + 20), Y0, w4, 150, t, b, col, fs=16)
para(c, "<b>Why 2012, not 1985?</b> The ideas were old. Three things arrived together:", MX, Y0 - 190, CW, st(19))
for i, (t, b) in enumerate([("Data", "the internet: billions of photos and pages to learn from"),
                            ("GPUs", "chips built for games turned out to do the maths 100× faster"),
                            ("Tricks", "better ways to train deep networks without them falling apart")]):
    card(c, MX + i * (w3 + 20), Y0 - 230, w3, 120, t, b, NAVY, fs=16.5)

# ================================================================== PART 5 · LANGUAGE & LLMS
c = D.new("Generative AI: making, not just choosing", 5, "The fourth circle")
card(c, MX, Y0, half, 220, "Our detector chooses", "Input: a payment pair. Output: <b>one number</b> (the chance "
     "it's a duplicate). It picks from answers that already exist.", TEAL, fs=17)
card(c, MX + half + 30, Y0, half, 220, "Generative AI creates", "Input: Asha's complaint. Output: <b>a new reply</b> "
     "that never existed before, word by word. Or a new image, a voice, a piece of code.", PURPLE, fs=17)
note(c, "simple", "Generative models learn what real text (or images) look like so well that they can produce more of "
     "it. An <b>LLM</b> is generative AI for text. To work with text, a network first needs it as numbers: "
     "<b>tokens</b> and <b>embeddings</b>.", MX, Y0 - 260, CW, fs=17)

c = D.new("Tokens: text cut into pieces", 5, "A model reads and writes tokens, not letters or words")
toks = words.tokens(EN)
x, y = MX, Y0 - 20
for t in toks:
    wdt = c.stringWidth(t, "Mono", 22) + 28
    if x + wdt > MX + CW:
        x, y = MX, y - 64
    c.setFillColor([LBLUE, LTEAL, LPURP, SOFT][toks.index(t) % 4]); c.roundRect(x, y - 44, wdt, 48, 8, fill=1, stroke=0)
    c.setFillColor(INK); c.setFont("Mono", 22); c.drawString(x + 14, y - 28, t); x += wdt + 10
note(c, "simple", f"Common words are one token; a word missing from the list (<b>taken</b>) is cut into several "
     f"pieces ('##' means 'joined to the piece before'). {CEN['words']} words became <b>{CEN['tokens']} tokens</b>. "
     "Real tokenizers have 50,000–200,000 pieces, so most English words are one token.", MX, y - 90, CW, fs=17)

c = D.new("Tokens are what you pay for", 5, "The same complaint, in English and in Hindi")
for i, (txt, cc, col) in enumerate([(EN, CEN, BLUE), (HI, CHI, ROSE)]):
    x = MX + i * (half + 30)
    if i == 0:
        para(c, f"<b>{txt}</b>", x, Y0, half, st(22, color=col))
    else:
        image(c, hindi_img(txt), x, Y0 + 6, h=40, border=False)
    big_number(c, x, Y0 - 70, half / 2 - 10, f"{cc['words']}", "words", col)
    big_number(c, x + half / 2 + 10, Y0 - 70, half / 2 - 10, f"{cc['tokens']}", "tokens", col)
note(c, "watch", "Fewer words in Hindi, but <b>more tokens</b>: our toy list, like many real ones, was built mostly "
     "from English. Models charge per token and can hold a fixed number of tokens at once (the <b>context "
     "window</b>), so the same meaning can cost more and fit less. Track 1 measures this on real models.",
     MX, Y0 - 230, CW, fs=17)

c = D.new("Embeddings: words as points", 5, "Similar meaning, nearby points")
m2 = words.map2d()
fig, ax = plt.subplots(figsize=(7.4, 4.4))
ax.scatter(m2.x, m2.y, s=12, c="#64748b")
hot = set(NEAR.word) | {"refund"}
for r in m2.itertuples():
    ax.annotate(r.word, (r.x, r.y), fontsize=9 if r.word in hot else 8,
                color="#B83A3A" if r.word == "refund" else "#1F6FB2" if r.word in hot else "#475569",
                weight="bold" if r.word in hot else "normal")
ax.set_xticks([]); ax.set_yticks([])
image(c, fig_img(fig), MX, Y0, w=half + 60)
note(c, "simple", f"Each word becomes a list of numbers ({len(words.DIMS)} here: how much it's about money, something "
     "going wrong, time, food, travel, feelings, energy). Real models use hundreds or thousands. Squashed to 2D, "
     "<b>money words cluster together</b>, food words together, feelings together.", MX + half + 90, Y0,
     half - 90, fs=17)

c = D.new("Cosine similarity: how close two meanings are", 5, "One formula, used by every search in the RAG track")
codebox(c, "cosine(a, b) = (a · b) / (|a| × |b|)      1 = same direction · 0 = unrelated", MX, Y0, CW, fs=20)
rows = [["Closest to “refund”", "similarity"]] + [[r.word, f"{r.similarity:.2f}"] for r in NEAR.itertuples()]
tbl(c, rows, [half * 0.6, half * 0.3], MX, Y0 - 90, fs=18)
note(c, "why", "Ask a help desk <i>'I was debited twice'</i> and a word-matching search finds nothing about "
     "'duplicate charge'. Search by embeddings finds it, because the meanings point the same way. That's the "
     "heart of <b>RAG</b> (Track 2). You write this formula in the notebook (✏️).", MX + half + 30, Y0 - 90, half,
     fs=17)

c = D.new("An LLM does one thing: guess the next token", 5, "Then add it, and guess again")
rows = [["After “your refund”, the next word is…", "probability"]] + \
       [[r[0], f"{r[1]:.0%}"] for r in NEXT.values]
tbl(c, rows, [half * 0.65, half * 0.3], MX, Y0, fs=19)
flow(c, MX, Y0 - 230, CW, 70, [("your refund", NAVY), ("+ was", BLUE), ("+ sent", TEAL), ("+ today", PURPLE),
                                ("+ .", ROSE)], gap=30, fs=18)
note(c, "simple", f"Our tiny model just counts which word follows which in {NSENT} invented help-desk sentences. It "
     "turns the counts into probabilities, picks one, adds it, and repeats. <b>Every LLM writes this way</b>, one "
     "token at a time.", MX + half + 30, Y0, half, fs=17)

c = D.new("From counting to a real LLM", 5, "Same job, vastly more context and knowledge")
rows = [["", "Our counting model", "A real LLM"],
        ["Looks back at", "1–3 words", "thousands to millions of tokens (the context window)"],
        ["Learned from", f"{NSENT} sentences", "trillions of tokens of text"],
        ["Stores", f"{LEARNED.loc[3, 'counts it stores']} counts", "billions of weights in a deep network"],
        ["How it reads context", "exact word match", "a transformer with <b>attention</b>: every token can look at "
                                                     "every other"],
        ["Training", "counting", "pre-training (guess the next token) → fine-tuning on good answers → "
                                 "learning from people's preferences"]]
tbl(c, rows, [CW * 0.2, CW * 0.25, CW * 0.55], MX, Y0, fs=16.5)
note(c, "interview", "'How does an LLM work?' → It's a deep neural network (a transformer) trained to predict the "
     "next token on a huge amount of text, then fine-tuned to follow instructions. At inference it generates one "
     "token at a time.", MX, Y0 - 380, CW, fs=17)

c = D.new("Looking further back helps", 5, "The same start, three amounts of context")
for i, k in enumerate((1, 2, 3)):
    card(c, MX + i * (w3 + 20), Y0, w3, 170, f"{k} word{'s' if k > 1 else ''} of context", f"“{GEN[k]}”",
         [AMBER, BLUE, TEAL][i], fs=18)
note(c, "simple", "With one word of context it strings likely pairs together and talks nonsense. With two or three "
     "it writes fluent sentences. Real LLMs look back thousands of tokens, which is why they stay on topic for "
     "pages. <b>Temperature</b> sets how adventurous each pick is: 0 = always the most likely word, higher = "
     "more variety (and more risk).", MX, Y0 - 210, CW, fs=17)

c = D.new("Hallucination: fluent, confident, made up", 5, "The most important slide for using LLMs safely")
para(c, f"<b>“{GEN[2]}”</b>", MX, Y0, CW, st(30, color=RED))
para(c, "Our model has never seen Asha's refund. It knows only that this sentence is a common way to continue "
     "'your refund'. It isn't lying; it has no idea what's true. It writes what's <b>likely</b>.",
     MX, Y0 - 70, CW, st(19))
note(c, "watch", "LLMs do exactly this, far more convincingly: invented facts, policies, citations, numbers. They're "
     "trained to sound right, not to be right. Never ship an LLM answer about money, health or law without a way "
     "to check it.", MX, Y0 - 180, half, fs=17)
note(c, "fde", "The fixes are most of the tracks ahead: give it the real documents to read (RAG), measure how often "
     "it's wrong (Evals), and wrap it in checks (Agents, Security).", MX + half + 30, Y0 - 180, half, fs=17)

c = D.new("What LLMs are good at, and not", 5, "Use them where 'likely text' is what you want")
card(c, MX, Y0, half, 320, "Good at", "• Drafting and rewriting: replies, summaries, emails<br/>• Reading messy text "
     "and pulling out what matters<br/>• Translating and explaining<br/>• Writing and fixing code<br/>• Answering "
     "from documents <b>you give it</b>", GREEN, fs=18)
card(c, MX + half + 30, Y0, half, 320, "Not good at (on its own)", "• Facts it wasn't given: it fills gaps with "
     "likely text<br/>• Exact arithmetic on big numbers<br/>• Knowing anything after its training date<br/>• Being "
     "the same every time<br/>• Keeping secrets it was shown", RED, fs=18)
note(c, "decision", "If a rule or a small model does the job (like our duplicate detector), use it: it's faster, "
     "cheaper and easier to check. Reach for an LLM when the input or output is language.", MX, Y0 - 360, CW, fs=17)

# ================================================================== PART 6 · WHERE NEXT
c = D.new("The roadmap: what each track answers", 6, "You're at Track 0; each track goes deep on one question")
rows = [["Track", "Name", "The question it answers", "What you'll meet"]] + \
       [[r[0], r[1], r[2], r[3]] for r in roadmap.tracks().values]
tbl(c, rows, [CW * 0.07, CW * 0.17, CW * 0.43, CW * 0.33], MX, Y0, fs=15.5, colours={1: SOFT})

c = D.new("Ideas from today that come back", 6, "The connections are the point of Track 0")
rows = [["Idea from this lesson", "Where it comes back"]] + [[r[0], r[1]] for r in roadmap.bridges().values]
tbl(c, rows, [CW * 0.3, CW * 0.7], MX, Y0, fs=16.5)

c = D.new("Now try it yourself", 6, "Free, no key, runs in seconds")
for i, (t, b, col) in enumerate([
        ("The notebook", "Ten parts, every line of code explained. Write the prediction, one step of gradient "
         "descent and cosine similarity yourself (✏️), and take the ten-question quiz.", BLUE),
        ("The playground", "Seven tabs with buttons instead of code: the map, rule vs model, roll the ball, "
         "memorise or understand, train a network, tokens and embeddings, and next-word guessing.", TEAL),
        ("The glossary", "28 words in one line each, from algorithm to prompt, in the notebook and the "
         "playground. Come back to it whenever a track uses a word you've forgotten.", GREEN)]):
    card(c, MX + i * (w3 + 20), Y0, w3, 230, t, b, col, fs=16.5)
note(c, "simple", "<b>What you take with you:</b> AI is the big circle; ML learns rules from examples; deep learning "
     "stacks layers to learn curves; generative AI makes new things; LLMs make text by guessing the next token. "
     "Always test on data the model never saw. LLMs write what's likely, not what's true. "
     "<b>Next: Track 1 · LLM Concepts.</b>", MX, Y0 - 270, CW, fs=17)

D.save()
print(f"Wrote {OUT}: {D.n} slides")
