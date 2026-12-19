"""The site guide: how to learn on AI Builder Labs, with RAG as the worked example (22 slides, A3 landscape).

    python deck/guide.py [screenshots dir] [output.pdf]

The screenshots are taken from the running site (scripts in the site repo), so the guide shows the real pages.
Meera, the learner in the example, is invented.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "deck"))

import fdefw  # noqa: E402

PLUM = fdefw.colors.HexColor("#2E1A47")
GOLD = fdefw.colors.HexColor("#C9A24B")
fdefw.PHASES = [("Before you start", PLUM), ("Watch", fdefw.BLUE), ("See & try", fdefw.TEAL), ("Build", fdefw.PURPLE),
                ("Level up & prove", fdefw.ROSE), ("Your plan", fdefw.GREEN)]

from fdefw import (AMBER, BLUE, CW, GREEN, GREY, INK, LIGHT, LINE, MX, PH, PHASES, PURPLE, PW, ROSE, TEAL, TOP,  # noqa: E402
                   Deck, arrowc, bullets, card, note, para, pill, st, tbl)
from PIL import Image  # noqa: E402

SHOTS = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/guide-shots")
OUT = sys.argv[2] if len(sys.argv) > 2 else "/home/user/output/AI_Foundations_How_To_Learn_Deck_A3.pdf"

D = Deck(OUT, "How to learn on AI Builder Labs", "The order that works: watch, see, try, build, level up, prove",
         "GUIDE · HOW TO LEARN ON AI BUILDER LABS", "Guide")
c = D.c
half = (CW - 30) / 2
w3 = (CW - 40) / 3
IMW = 700  # screenshot width on the slide
SIDE = CW - IMW - 34


def shot(name, w=IMW, x=MX, ytop=TOP, crop=None):
    """A site screenshot, framed like a browser window. Returns the height drawn."""
    im = Image.open(SHOTS / f"{name}.png").convert("RGB")
    if crop:
        W, H = im.size
        im = im.crop((0, int(H * crop[0]), W, int(H * crop[1])))
    im.thumbnail((1700, 1700))
    iw, ih = im.size
    h = w * ih / iw
    c.setFillColor(LIGHT); c.roundRect(x - 1, ytop - h - 24, w + 2, h + 25, 8, fill=1, stroke=0)
    for i, col in enumerate(("#E0796B", "#E5B94E", "#7CBF6B")):
        c.setFillColor(fdefw.colors.HexColor(col)); c.circle(x + 14 + i * 14, ytop - 12, 4, fill=1, stroke=0)
    c.drawImage(fdefw.ImageReader(im), x, ytop - 24 - h, w, h)
    c.setStrokeColor(LINE); c.setLineWidth(1); c.roundRect(x - 1, ytop - h - 24, w + 2, h + 25, 8, fill=0, stroke=1)
    return h + 24


def side(items, ytop=TOP, num=True, color=BLUE, fs=16):
    return bullets(c, items, MX + IMW + 34, ytop, SIDE, st(fs), gap=10, color=color, num=num)


def step_badge(n, label, col):
    """The 'Step N' tag in the top right of a step slide."""
    pill(c, PW - MX - 190, PH - 112, 190, 40, "STEP %d · %s" % (n, label.upper()), col, 13)


# ================================================================== 1 COVER
def cover():
    D.n = 1
    c.setFillColor(PLUM); c.rect(0, 0, PW, PH, fill=1, stroke=0)
    steps = [("Watch", BLUE), ("See", TEAL), ("Try", TEAL), ("Build", PURPLE), ("Level up", ROSE), ("Go deeper", ROSE),
             ("Prove it", GREEN)]
    x0, y0 = PW * 0.58, PH * 0.74
    for i, (s, col) in enumerate(steps):
        y = y0 - i * 64
        c.setFillColor(col); c.roundRect(x0 + i * 26, y, 250, 46, 10, fill=1, stroke=0)
        c.setFillColor(fdefw.colors.white); c.setFont("Sans-B", 18)
        c.drawString(x0 + i * 26 + 18, y + 16, "%d  %s" % (i + 1, s))
    c.setFillColor(GOLD); c.rect(MX + 20, PH * 0.68, 60, 6, fill=1, stroke=0)
    c.setFillColor(fdefw.colors.white); c.setFont("Sans-B", 17)
    c.drawString(MX + 20, PH * 0.68 + 24, "GUIDE · BEFORE YOU START · FREE")
    c.setFont("Sans-B", 58); c.drawString(MX + 20, PH * 0.68 - 76, "How to learn here")
    c.setFont("Sans", 23); c.setFillColor(fdefw.colors.HexColor("#D9CCEB"))
    for i, t in enumerate(["The order that works on this site:", "watch it, see it move, break it, build it,",
                           "then level up and prove it.", "Shown on one track, RAG, in about 25 minutes."]):
        c.drawString(MX + 20, PH * 0.68 - 130 - 32 * i, t)
    bw = (PW * 0.52 - MX - 20 - 5 * 8) / 6
    for i, (s, col) in enumerate(PHASES):
        x = MX + 20 + i * (bw + 8)
        c.setFillColor(col if i else fdefw.colors.HexColor("#4A3470")); c.roundRect(x, 110, bw, 44, 8, fill=1, stroke=0)
        c.setFillColor(fdefw.colors.white); c.setFont("Sans-B", 10); c.drawCentredString(x + bw / 2, 127, s)
        c.linkAbsolute("", "phase%d" % (i + 1), Rect=(x, 110, x + bw, 154), thickness=0)
    c.setFont("Sans", 13); c.setFillColor(fdefw.colors.HexColor("#B7A8CF"))
    c.drawString(MX + 20, 66, "Meera, the learner in this guide, is invented. The screenshots are the real site; "
                              "your progress and plan will look different.")
    c.bookmarkPage("cover"); c.addOutlineEntry("Cover", "cover", level=0)


cover()

# ================================================================== PART 1 · BEFORE YOU START
c = D.new("This guide in one slide", 1, "Seven steps, the same on every track. We walk them once on RAG.")
pills = [("1 Watch", BLUE), ("2 See", TEAL), ("3 Try", TEAL), ("4 Build", PURPLE), ("5 Level up", ROSE),
         ("6 Go deeper", ROSE), ("7 Prove it", GREEN)]
fdefw.flow(c, MX, TOP - 70, CW, 60, pills, gap=22, fs=16)
y = TOP - 110
card(c, MX, y, w3, 230, "The idea",
     "Every lesson here comes in four forms: <b>slides you can listen to</b>, a <b>live diagram</b>, a "
     "<b>playground</b> you can break, and a <b>notebook</b> you can run. Used in the right order, each one makes "
     "the next one easy.", BLUE)
card(c, MX + w3 + 20, y, w3, 230, "The example",
     "<b>Meera</b> (invented) is a software developer. She has done Track 0 and wants to build a help assistant "
     "that answers from her company's documents. Her next track is <b>Track 2 · RAG</b>. She has about "
     "<b>45 minutes a day</b>.", PURPLE)
card(c, MX + 2 * (w3 + 20), y, w3, 230, "What you leave with",
     "Where everything is on the site, how to use each part well, what to do when you are stuck, and "
     "<b>Meera's three-week plan</b>, which you can copy for any track.", GREEN)
note(c, "simple", "Hear the idea, see it move, break it yourself, then build it. Skipping straight to the notebook is "
     "the most common reason people get stuck.", MX, y - 260, CW, 16)

c = D.new("Why this order works", 1, "Each step answers a different question, and prepares the next one")
tbl(c, [["Step", "What you do", "The question it answers", "Time on RAG"],
        ["1 Watch", "Listen to the deck, slide by slide", "What is the idea, and why does it matter?", "2 days"],
        ["2 See", "Press the buttons on a live diagram", "How do the pieces work together?", "½ day"],
        ["3 Try", "Do the playground missions, break things", "What happens when I change it?", "1–2 days"],
        ["4 Build", "Run the lab notebook in Google Colab", "Can I make it work in code?", "5 days"],
        ["5 Level up", "Repeat 1–4 at Intermediate and Advanced", "What are the trade-offs and numbers?", "4 days"],
        ["6 Go deeper", "One topic all the way down (a deep dive)", "What are all the options, and which one fits?", "1 day"],
        ["7 Prove it", "Answer interview questions out loud", "Can I explain it without notes?", "1 day"]],
    [150, 330, 400, CW - 880], MX, TOP - 10, fs=15.5)
note(c, "why", "Listening first gives you the words. Seeing and trying give you a feel for it. Building makes it "
     "stick. Explaining it out loud shows you what you have really learned.", MX, TOP - 410, half, 15)
note(c, "watch", "Don't binge. Ten to twenty slides a day, every day, beats a whole deck on a Sunday. The site "
     "keeps a streak to help.", MX + half + 30, TOP - 410, half, 15)

c = D.new("Find your starting point", 1, "Home page · 'Where do you want to start?'")
shot("chooser", crop=(0.0, 0.62))
side(["Pick the line closest to you. The path chips underneath link straight to the right tracks.",
      "<b>New to AI?</b> Do <b>Track 0 · Start Here</b> first. It is free and every track assumes it.",
      "Meera picks <b>I build software</b>: LLM Concepts → RAG → AI Agents → Evals.",
      "You can change your path any time. Nothing is locked to the choice."])
note(c, "simple", "Track 0 is the one real prerequisite. After it, follow the order of your path.",
     MX + IMW + 34, TOP - 380, SIDE, 15)

c = D.new("The site in one slide", 1, "Five sections in the menu, plus My learning and this Guide")
rows = [("Learn", "The tracks in order: decks, labs, diagrams", BLUE),
        ("Practice", "Every playground, with filters and missions", TEAL),
        ("Build", "Client projects worked end to end", PURPLE),
        ("Go deeper", "One topic all the way down", ROSE),
        ("Prepare", "Interview questions and a mock interview", GREEN),
        ("Guide", "This guide and your first-steps checklist", fdefw.colors.HexColor("#4A3470")),
        ("My learning", "Your progress, streak, goal and what's next", AMBER)]
yy = TOP
for name, what, col in rows:
    pill(c, MX, yy - 50, 170, 50, name, col, 16)
    para(c, what, MX + 186, yy - 14, 300, st(15.5))
    yy -= 66
shot("track", w=CW - 540, x=MX + 540, crop=(0.0, 0.75))
note(c, "simple", "Learn is where you start. The other sections are the same material grouped another way.",
     MX + 540, 200, CW - 540, 15)

c = D.new("Search and Ask AI", 1, "Two ways to find anything: Ctrl K for where it is, Ask AI for what it means")
shot("search", w=half, crop=(0.0, 0.9))
shot("ask", w=half, x=MX + half + 30, crop=(0.0, 0.9))
para(c, "<b>Ctrl K</b> (⌘K on a Mac) opens search from any page. It finds pages, playgrounds, concepts and the "
     "exact slide where something is taught.", MX, 200, half, st(15.5))
para(c, "<b>Ask AI</b> answers from the course itself and shows the slides it used, so you can check it. On any "
     "slide, 'Ask AI about this slide' can explain it simpler or quiz you.", MX + half + 30, 200, half, st(15.5))

# ================================================================== PART 2 · WATCH
c = D.new("Your syllabus: the track page", 2, "Learn › RAG · everything for one track on one page")
shot("track", crop=(0.0, 0.9))
side(["<b>Levels</b>: Beginner (46 slides), Intermediate (64), Advanced (90). Combined has all three, linked.",
      "The bar under the title jumps to <b>Live diagrams</b>, <b>Go deeper</b>, <b>Labs</b>, the "
      "<b>Playground</b> and <b>Prepare</b>.",
      "Start at <b>Beginner</b>, even if you code. It gives the story the labs build on.",
      "The first 5 Beginner slides of every track are free; the rest come with the Narrated plan."])

c = D.new("Step 1 · Watch the deck", 2, "RAG › Beginner · the slide player")
step_badge(1, "Watch", BLUE)
shot("player")
side(["<b>Listen</b> reads the slide aloud. The words appear in <b>Captions</b>.",
      "<b>Explain simply</b> switches to plain words and a mini glossary.",
      "<b>Key terms</b> under the captions define the new words on this slide.",
      "<b>Ask AI about this slide</b> explains it another way or quizzes you.",
      "A slide counts as done after 10 seconds, or when its narration ends."])

c = D.new("How to watch well", 2, "Five habits that make the slides stick")
step_badge(1, "Watch", BLUE)
for i, (t, b) in enumerate([
        ("Listen once in full", "Let the narration run. Don't read ahead; the slide is built to be heard and seen."),
        ("Switch, don't skip", "Lost? Press Explain simply and replay the slide, instead of moving on."),
        ("Say it back", "At the end of each part, pause and say the idea in one sentence, out loud."),
        ("Write three questions", "Keep three questions per session. Ask AI or the next lab will answer them."),
        ("Stop at 20", "Ten to twenty slides a session. Your daily goal on My learning counts them.")]):
    card(c, MX + (i % 3) * (w3 + 20), TOP - (i // 3) * 210, w3, 190, "%d. %s" % (i + 1, t), b,
         [BLUE, TEAL, PURPLE, ROSE, GREEN][i], fs=16, tfs=18)
note(c, "simple", "Meera listens to Beginner slides 1–23 on day 2 and 24–46 on day 3, and replays the two she found "
     "hard with Explain simply.", MX + 2 * (w3 + 20), TOP - 210, w3, 16)

# ================================================================== PART 3 · SEE & TRY
c = D.new("Step 2 · See it working", 3, "Live diagrams · RAG has five, D9 to D13")
step_badge(2, "See", TEAL)
shot("diagram")
side(["A live diagram is one real system on one screen, with its explanation beside it.",
      "Press the buttons (Ingest all, change the chunk size) and watch each step change.",
      "<b>Concepts used</b> tags jump back to the slide that teaches each idea.",
      "Narrated like the decks. The first diagram of every track is free."], color=TEAL)

c = D.new("Step 3 · Try it in the playground", 3, "Practice › RAG Concepts Playground · missions")
step_badge(3, "Try", TEAL)
shot("playground")
side(["Each tab changes one step: the parser, the chunks, the search, the filters, the reranker.",
      "<b>Start with a mission</b>: a short guided tour, one per tab, with three questions to check yourself.",
      "Then <b>break it on purpose</b>: tiny chunks, no reranker, the wrong filter. See what fails.",
      "Every track's playground is listed under Practice, with a Free only filter."], color=TEAL)

c = D.new("How to try well", 3, "A playground teaches most when you guess first")
step_badge(3, "Try", TEAL)
fdefw.flow(c, MX, TOP - 80, CW, 70, [("Predict\nwhat will happen", BLUE), ("Change\none setting", TEAL),
                                     ("Look at\nthe result", PURPLE), ("Explain\nthe difference", GREEN)], fs=17)
tbl(c, [["Meera's experiment", "Her guess", "What happened", "What she learned"],
        ["Chunk size 400 → 50 words", "Better: more precise pieces", "Answers lost their context",
         "Too small cuts the answer in half"],
        ["Turn the reranker off", "No real change", "The right chunk fell from 1st to 4th",
         "Search finds; the reranker orders"],
        ["Remove the product filter", "More results, fine", "An old policy came back first",
         "Filters stop right-looking wrong answers"]],
    [270, 260, 290, CW - 820], MX, TOP - 190, fs=15)
note(c, "simple", "Write down one surprise per mission. Those surprises are what you will remember in a month.",
     MX, TOP - 420, CW, 16)

# ================================================================== PART 4 · BUILD
c = D.new("Step 4 · Run the lab", 4, "RAG › Labs · notebooks that run in Google Colab")
step_badge(4, "Build", PURPLE)
shot("labs", crop=(0.0, 0.85))
side(["<b>Get notebook</b> downloads the .ipynb file.",
      "Open <b>colab.research.google.com</b>, then File › Upload notebook.",
      "Run the first cell. It downloads the course kit. No install, no API key.",
      "Run all once to see it work, then go back and read it cell by cell.",
      "Lab 0 of every track is free; the rest come with the Narrated plan."], color=PURPLE)

c = D.new("Inside a notebook", 4, "What you will find, and what to do with it")
step_badge(4, "Build", PURPLE)
for i, (t, b, col) in enumerate([
        ("What / Why comments", "Every line of code says what it does and why. Read them; they are the lesson.", BLUE),
        ("✏️ Exercises", "Small gaps to fill in. They check themselves and tell you if you got it.", PURPLE),
        ("Key or no key", "Runs on recorded answers with no key. Add your own key in Colab Secrets for real calls, with a spending cap.", TEAL),
        ("Solution", "The finished notebook. Open it after you try, not before.", GREEN),
        ("Manager guide", "One page on what the lab means for a team: cost, risk and decisions.", AMBER),
        ("Quiz", "Questions at the end of each lab. Score yourself honestly.", ROSE)]):
    card(c, MX + (i % 3) * (w3 + 20), TOP - (i // 3) * 200, w3, 180, t, b, col, fs=16, tfs=18)
note(c, "fde", "Run it, then change one thing: your own document, your own question, a different number. "
     "That is where it turns from reading into building.", MX, TOP - 420, CW, 16, title="Make it yours")

c = D.new("When you get stuck", 4, "Climb the ladder one rung at a time")
step_badge(4, "Build", PURPLE)
rungs = [("1  Re-read the What / Why comment above the cell", BLUE),
         ("2  Replay the slide with Explain simply (search finds it)", TEAL),
         ("3  Ask AI: it answers from the course and shows its slides", PURPLE),
         ("4  Compare with the Solution notebook, line by line", ROSE),
         ("5  Move on, mark it, and come back tomorrow", GREEN)]
for i, (t, col) in enumerate(rungs):
    pill(c, MX + i * 40, TOP - 70 - i * 82, 570, 60, t, col, 17)
note(c, "watch", "Don't sit on one error for an hour. Rung 5 is a real answer: the next lab often explains it.",
     MX + 760, TOP - 40, CW - 760, 16)
note(c, "simple", "Colab disconnected? Runtime › Run all again. The first cell re-downloads the kit in seconds.",
     MX + 760, TOP - 220, CW - 760, 16)

# ================================================================== PART 5 · LEVEL UP & PROVE
c = D.new("Step 5 · Level up", 5, "Repeat the loop at each level: watch, see, try, build")
step_badge(5, "Level up", ROSE)
tbl(c, [["Level", "What it is", "Who it's for", "Meera's labs"],
        ["Beginner", "The ideas, the story and the playground. No code.", "Everyone",
         "Lab 0 · From LLM to RAG"],
        ["Intermediate", "The notebooks, with ✏️ exercises that check themselves.", "Engineers and analysts",
         "Labs 1–4: collect & parse, chunk, embed & index, rewrite"],
        ["Advanced", "The numbers, the trade-offs, the solutions and the capstone.", "Builders who will own it",
         "Labs 5–7 and the Capstone"],
        ["Combined", "All three levels in one deck, every concept linked.", "Review and look-ups",
         "Use it to revise"]],
    [170, 400, 230, CW - 800], MX, TOP - 10, fs=15.5)
note(c, "simple", "Each level adds depth to the same story, so the Beginner ideas come back with code, then with "
     "numbers. That repetition is on purpose.", MX, TOP - 320, CW, 16)

c = D.new("Step 6 · Go deeper", 5, "Go deeper › RAG Levels · one topic, all the way down")
step_badge(6, "Go deeper", ROSE)
shot("deeper", crop=(0.0, 0.9))
side(["Deep dives take one idea from a track and open it up: every option, how each works, how to choose.",
      "For RAG: <b>RAG Levels</b>, seven levels from keyword search to a check before every answer.",
      "The first 8 slides, the playground and the notebook are free.",
      "Do it <b>after</b> the track: it assumes the track's words."], color=ROSE)

c = D.new("Step 7 · Prove it", 5, "Prepare · interview questions and a mock interview")
step_badge(7, "Prove it", GREEN)
shot("prepare", crop=(0.0, 0.9))
side(["Each question is asked first. <b>Answer out loud</b> before you look.",
      "Then the strong answer, a diagram and a <b>4-point checklist</b> to score yourself.",
      "Beginner, Intermediate and Advanced decks; RAG questions are in all three.",
      "The mock interview playground is free. Use it at the end of every track."], color=GREEN)

c = D.new("Track your progress", 5, "My learning · your dashboard")
shot("dashboard", crop=(0.0, 0.9))
side(["<b>Continue learning</b> takes you back to the exact slide.",
      "<b>Weekly goal</b> (days) and <b>daily goal</b> (slides) keep the habit going.",
      "<b>Your tracks</b> shows only what you started; the rest are one click away.",
      "Progress is saved on this device. Use the same browser to keep your streak."], color=AMBER)

# ================================================================== PART 6 · YOUR PLAN
c = D.new("Meera's plan: three weeks of RAG", 6, "About 45 minutes a day, 5 days a week (invented example)")
plan = [["Day", "Week 1 · Watch, see, try", "Day", "Week 2 · Build", "Day", "Week 3 · Level up and prove"],
        ["1", "This guide; set goal: 5 days, 10 slides", "6", "Lab 0 From LLM to RAG in Colab", "11",
         "Advanced deck, slides 1–45"],
        ["2", "Beginner slides 1–23, Listen in full", "7", "Intermediate 1–32 + Lab 1 Collect & parse", "12",
         "Advanced deck, slides 46–90"],
        ["3", "Beginner 24–46; replay hard ones simply", "8", "Intermediate 33–64 + Lab 2 Chunk", "13",
         "Lab 7 Measure + diagram D13"],
        ["4", "Diagrams D9, D10; missions 1–3", "9", "Lab 3 Embed & index + Lab 4 Rewrite", "14",
         "Capstone; RAG Levels deep dive"],
        ["5", "Missions 4–7; break it; 3 surprises", "10", "Labs 5 Rank + 6 Cite; diagrams D11, D12", "15",
         "Interview questions out loud; mock interview"]]
cw = (CW - 3 * 50) / 3
tbl(c, plan, [50, cw, 50, cw, 50, cw], MX, TOP - 10, fs=14.5, firstbold=False,
    colours={})
note(c, "simple", "Missed a day? Don't double up. Move the plan back a day; the streak counts days, not hours.",
     MX, TOP - 330, half, 15)
note(c, "why", "Week 1 is all the free and no-code parts, so you can tell in five days whether this way of "
     "learning suits you.", MX + half + 30, TOP - 330, half, 15)

c = D.new("Copy the plan to any track", 6, "The same three weeks work for LLM Concepts, Agents, Evals and the rest")
for i, (t, b, col) in enumerate([
        ("Week 1 · Watch, see, try", "Beginner deck in two sittings. The track's live diagrams. Every playground "
         "mission, then break it on purpose.", TEAL),
        ("Week 2 · Build", "Lab 0, then the Intermediate deck, half a deck a day, with one or two labs alongside "
         "each half.", PURPLE),
        ("Week 3 · Level up and prove", "Advanced deck and the last labs, the capstone, the track's deep dive, "
         "then its interview questions, out loud.", GREEN)]):
    card(c, MX + i * (w3 + 20), TOP, w3, 230, t, b, col, fs=16, tfs=18)
tbl(c, [["Bigger track?", "Agents (11 labs) and Evals (12 labs): give Week 2 an extra week."],
        ["Short on time?", "Keep the order, halve the daily amount. Six weeks at 20 minutes works."],
        ["Already know it?", "Skim Beginner with Explain simply, then start at the labs."],
        ["Projects (Build)?", "Do them after Track 2 or 4: deck, playground, then the project notebook."]],
    [230, CW - 230], MX, TOP - 270, fs=15.5, head=False)

c = D.new("Your first steps", 6, "The Guide page ticks these off as you go")
for i, (t, col) in enumerate([("1  Pick your starting point on the home page", PLUM),
                              ("2  Watch one lesson, at least 5 slides", BLUE),
                              ("3  Try a playground mission", TEAL),
                              ("4  Run a Lab 0 notebook in Colab", PURPLE),
                              ("5  Set your weekly goal on My learning", GREEN)]):
    pill(c, MX, TOP - 64 - i * 76, 620, 58, t, col, 17)
card(c, MX + 680, TOP, CW - 680, 240, "Free, to get started",
     "Track 0 · Start Here, all of it · this Guide · the first 5 slides of each Beginner deck · the first live diagram "
     "of each track · every Lab 0 · the LLM Concepts playground · deep-dive playgrounds and notebooks · the mock "
     "interview.", GREEN, fs=15)
card(c, MX + 680, TOP - 260, CW - 680, 140, "With the Narrated plan",
     "Every slide and narration, every lab and solution, and every playground.", PURPLE, fs=15)
note(c, "simple", "Next: open Learn › RAG, press Beginner, and press Listen.", MX + 680, TOP - 420, CW - 680, 16,
     title="Start now")

D.save()
print(OUT, D.n)
