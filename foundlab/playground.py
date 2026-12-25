"""The Start Here Playground: from AI to LLMs, with buttons instead of code.

    from foundlab.playground import launch
    launch()            # in Colab: prints a public link to share; elsewhere http://127.0.0.1:7860

Seven tabs: the map (AI ⊃ ML ⊃ deep learning ⊃ generative AI ⊃ LLMs); a rule against a learned model on ExampleBank's
duplicate payments; a ball rolling down the loss; memorising vs understanding; a tiny neural network; tokens and
embeddings; and a next-word model that writes, fluently and sometimes wrongly. No API key, nothing leaves the page.
"""
from __future__ import annotations

import os
import sys
import warnings

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from . import data as D, learn as L, neural as N, nextword as NW, overfit as O, roadmap, rules as R, words as W  # noqa: E402

warnings.filterwarnings("ignore", message=".*IProgress not found.*")
CSS = ".gradio-container {max-width: 1200px !important} .t0-big {font: 700 26px system-ui} " \
      ".tok {display:inline-block;margin:2px;padding:3px 7px;border-radius:6px;font:14px ui-monospace,monospace}"
GREEN, RED, AMBER, BLUE = "#15803d", "#b91c1c", "#b45309", "#2563eb"
TOK_COLORS = ["#dbeafe", "#fce7f3", "#dcfce7", "#fef3c7", "#ede9fe", "#ffedd5"]
CONTEXTS = ["1 word", "2 words", "3 words"]


def _fig(w=7.5, h=4.2):
    fig, ax = plt.subplots(figsize=(w, h), dpi=100)
    ax.spines[["top", "right"]].set_visible(False)
    return fig, ax


def _big(text, color="#0f172a", sub=""):
    return f"<div class='t0-big' style='color:{color}'>{text}</div><div>{sub}</div>"


# ------------------------------------------------------------------ 1 · the map
def brief_md() -> str:
    return ("**Start here.** Before the tracks, one picture: how *AI*, *machine learning*, *deep learning*, "
            "*generative AI* and *LLMs* fit inside each other, and what each one does for **ExampleBank**, where John "
            "was charged twice for his ₹2,340 electricity bill. Every tab is something you can run: a rule, a model "
            "that learns, a tiny neural network, tokens, embeddings, and a model that writes. ExampleBank, John and "
            "every number here are invented for teaching.")


def map_view():
    fig, ax = _fig(7.2, 5.2)
    ax.axis("off")
    colors = ["#e0e7ff", "#dbeafe", "#dcfce7", "#fef9c3", "#ffedd5"]
    for i, ((name, _, _), c) in enumerate(zip(roadmap.CIRCLES, colors)):
        r = 1 - i * 0.18
        ax.add_patch(plt.Circle((0, -0.18 * i * 0.9), r, color=c, ec="#475569", lw=1))
        ax.text(0, -0.18 * i * 0.9 + r - 0.09, name, ha="center", va="center", fontsize=10, weight="bold")
    ax.set_xlim(-1.05, 1.05); ax.set_ylim(-1.75, 1.05); ax.set_aspect("equal")
    return fig, roadmap.circles(), roadmap.tracks(), roadmap.bridges()


# ------------------------------------------------------------------ 2 · rule or learn?
def _people_flags(flags_rule, flags_model=None):
    out = D.PEOPLE[["person", "merchant", "amount", "minutes_apart", "what happened"]].copy()
    out["really a duplicate?"] = np.where(D.PEOPLE.duplicate == 1, "yes", "no")
    out["the rule says"] = np.where(flags_rule, "duplicate", "fine")
    if flags_model is not None:
        out["the model says"] = np.where(flags_model, "duplicate", "fine")
    return out


def rule_view(minutes: float, same_amount: bool):
    te = D.payments("test")
    s = R.score(R.apply(te, minutes, same_amount), te.duplicate)
    head = _big(f"The rule: caught {s['recall %']}% of duplicates · {s['false alarms']} false alarms",
                AMBER, f"Same merchant{', same amount' if same_amount else ''}, within {minutes:g} minutes · "
                       f"on 1,000 payments it never saw")
    return head, pd.DataFrame([s]), _people_flags(R.apply(D.PEOPLE, minutes, same_amount))


def model_view(minutes: float, same_amount: bool):
    te = D.payments("test")
    m = L.train()
    s_m = R.score(m.predict(te), te.duplicate)
    s_r = R.score(R.apply(te, minutes, same_amount), te.duplicate)
    head = _big(f"The model: caught {s_m['recall %']}% of duplicates · {s_m['false alarms']} false alarms", GREEN,
                "Learned from 2,000 labelled payments in 300 small steps · scored on the same 1,000 new payments")
    comp = pd.DataFrame([{"": f"the rule ({minutes:g} min)", **s_r}, {"": "the learned model", **s_m}])
    fig, ax = _fig(6.5, 3.2)
    ax.plot(m.losses, color=BLUE)
    ax.set_xlabel("training step"); ax.set_ylabel("loss (how wrong)")
    ax.set_title("Training: the loss goes down as it learns", fontsize=10)
    return head, comp, m.weights(), fig, _people_flags(R.apply(D.PEOPLE, minutes, same_amount), m.predict(D.PEOPLE))


# ------------------------------------------------------------------ 3 · how a model learns
def descend_view(lr: float, steps: float):
    path = L.descend(float(lr), int(steps))
    last = path.iloc[-1]
    if not np.isfinite(last.loss) or last.loss > 50:
        head = _big(f"Learning rate {lr:g}: it blew up (loss {last.loss:,.0f})", RED, "Each step overshoots the bottom "
                    "by more than the last.")
    elif abs(last.w - 3) < 0.05:
        head = _big(f"Learning rate {lr:g}: reached the bottom (loss {last.loss:.2f})", GREEN,
                    f"w = {last.w:.2f} after {int(steps)} steps; the lowest loss is 1.00 at w = 3.")
    else:
        head = _big(f"Learning rate {lr:g}: still on the way (loss {last.loss:.2f})", AMBER,
                    f"w = {last.w:.2f} after {int(steps)} steps; the bottom is at w = 3.")
    fig, ax = _fig(6.8, 3.8)
    ws = np.linspace(-6, 12, 200)
    ax.plot(ws, L.bowl(ws), color="#94a3b8")
    shown = path[path.loss < 400]
    ax.plot(shown.w, shown.loss, "o-", color=RED, ms=5)
    ax.set_ylim(0, 110); ax.set_xlim(-6, 12)
    ax.set_xlabel("the weight w"); ax.set_ylabel("loss"); ax.set_title("The ball rolling downhill", fontsize=10)
    return head, path, fig


# ------------------------------------------------------------------ 4 · memorise or understand?
def overfit_view(degree: float):
    f = O.fit(int(degree))
    seen, new = f["error on the 12 months it saw (₹)"], f["error on 60 new months (₹)"]
    if new > 3 * seen and new > 300:
        head = _big(f"Wiggliness {int(degree)}: it memorised (new months off by ₹{new:,})", RED,
                    f"Off by ₹{seen:,} on the months it saw, ₹{new:,} on new ones.")
    elif seen > 220:
        head = _big(f"Wiggliness {int(degree)}: too simple (off by ₹{new:,})", AMBER,
                    "A straight line can't follow bills that rise in both hot and cold months.")
    else:
        head = _big(f"Wiggliness {int(degree)}: it learned the pattern (new months off by ₹{new:,})", GREEN,
                    f"About as good on new months (₹{new:,}) as on the ones it saw (₹{seen:,}).")
    fig, ax = _fig(6.8, 3.8)
    ax.scatter(f["test"]["temperature °C"], f["test"]["bill ₹"], s=12, color="#94a3b8", label="60 new months")
    ax.scatter(f["train"]["temperature °C"], f["train"]["bill ₹"], s=34, color=BLUE, label="12 months it saw")
    c = f["curve"]
    ax.plot(c["temperature °C"], c["predicted bill ₹"].clip(0, 6000), color=RED, label="its curve")
    ax.set_ylim(0, 4500); ax.set_xlabel("average temperature that month (°C)"); ax.set_ylabel("electricity bill (₹)")
    ax.legend(fontsize=8, frameon=False)
    return head, O.table(), fig


# ------------------------------------------------------------------ 5 · deep learning
def neural_view(hidden: float):
    h = int(hidden)
    tr, te = N.card_payments(600, 5), N.card_payments(400, 9)
    net = N.Net(h).fit(tr)
    acc = net.accuracy(te)
    head = _big(f"{'A straight line' if h == 0 else f'{h} hidden neurons'}: {acc}% right on new payments",
                GREEN if acc >= 90 else AMBER if acc >= 75 else RED,
                "Half of these payments are unusual, so guessing gets 50%.")
    g = net.grid(70)
    fig, ax = _fig(6.4, 4.2)
    hh = g["hour"].values.reshape(70, 70); rr = g["amount vs usual"].values.reshape(70, 70)
    ax.contourf(hh, rr, g["p(unusual)"].values.reshape(70, 70), levels=[0, 0.5, 1], colors=["#dcfce7", "#fee2e2"])
    for lab, col, mk in ((0, GREEN, "o"), (1, RED, "x")):
        s = te[te.unusual == lab]
        ax.scatter(s["hour"], s["amount vs usual"], s=10, color=col, marker=mk,
                   label="normal" if lab == 0 else "unusual")
    ax.set_yscale("log"); ax.set_xlabel("hour of the day"); ax.set_ylabel("amount ÷ the customer's usual")
    ax.set_title("Green area: the network says normal · red: unusual", fontsize=10)
    ax.legend(fontsize=8, loc="upper left", frameon=True, markerscale=2.5)
    return head, N.compare(), fig


# ------------------------------------------------------------------ 6 · words to numbers
def tokens_view(text: str):
    t = W.tokens(text or "")
    chips = "".join(f"<span class='tok' style='background:{TOK_COLORS[i % len(TOK_COLORS)]}'>{x}</span>"
                    for i, x in enumerate(t))
    c = W.count(text or "")
    return (_big(f"{c['tokens']} tokens", BLUE, f"{c['words']} word{'s' if c['words'] != 1 else ''} · {c['characters']} characters · "
                 "'##' marks a piece that continues the word before it") + f"<div style='margin-top:8px'>{chips}</div>")


def similar_view(word: str):
    near = W.nearest(word, 6)
    m = W.map2d()
    fig, ax = _fig(6.8, 4.6)
    ax.scatter(m.x, m.y, s=14, color="#94a3b8")
    for _, r in m.iterrows():
        hot = r.word == word or r.word in set(near.word)
        ax.annotate(r.word, (r.x, r.y), fontsize=9 if hot else 8, color=RED if r.word == word else BLUE if hot else "#475569",
                    weight="bold" if hot else None, xytext=(3, 2), textcoords="offset points")
    ax.set_xticks([]); ax.set_yticks([]); ax.set_title("Words as points: close together ≈ similar meaning", fontsize=10)
    v = W.table().loc[[word]]
    return _big(f"Closest to “{word}”: {', '.join(near.word[:3])}", BLUE), near, v, fig


# ------------------------------------------------------------------ 7 · next word
def _ctx(label: str) -> int:
    return CONTEXTS.index(label) + 1 if label in CONTEXTS else 2


def next_view(text: str, context: str):
    m = NW.NGram(_ctx(context))
    t = m.next_words(text or "")
    if t.empty:
        return _big("It has never seen these words in this order", AMBER,
                    "An n-gram model knows nothing outside its 51 sentences. An LLM has seen far more text, but the "
                    "same is true of anything after its training."), t
    return _big(f"Most likely next word: “{t.iloc[0]['next word']}” ({t.iloc[0]['probability']:.0%})", BLUE,
                f"From {len(NW.sentences())} help-desk sentences, looking at the last {context}."), t


def write_view(text: str, context: str, temperature: float, seed: float):
    m = NW.NGram(_ctx(context))
    out = m.generate(text or "", 30, float(temperature), int(seed))
    return (_big("It wrote:", BLUE) + f"<div style='font:18px system-ui;margin:6px 0'>“{out}”</div>"
            "<div style='color:#b45309'>⚠️ Fluent isn't true: this model has never seen John's account. It continues "
            "patterns from its training text. Track 2 (RAG) gives a model the real facts; Track 5 (Evals) checks it.</div>")


# ------------------------------------------------------------------ the app
def build_ui():
    import gradio as gr
    with gr.Blocks(title="Start Here Playground") as demo:
        gr.HTML('<div style="font:700 24px system-ui;margin:4px 0">🧭 Track 0 · Start Here: from AI to LLMs</div>'
                '<div style="font:14px system-ui;color:#4b5563">Rules, machine learning, deep learning, tokens, '
                'embeddings and next-word prediction, each one something you can run. Free, no key needed.</div>')
        with gr.Tab("🗺️ The map"):
            gr.Markdown(brief_md())
            mb = gr.Button("Show the map", variant="primary")
            mp = gr.Plot(label="AI ⊃ ML ⊃ deep learning ⊃ generative AI ⊃ LLMs")
            mc = gr.Dataframe(label="The five circles", wrap=True)
            mt = gr.Dataframe(label="The tracks, and the question each one answers", wrap=True)
            mbr = gr.Dataframe(label="Where each idea comes back", wrap=True)
            gr.Dataframe(roadmap.glossary(), label="The words you'll meet in every track", wrap=True)
            mb.click(map_view, None, [mp, mc, mt, mbr])
        with gr.Tab("⚖️ Rule or learn?"):
            gr.Markdown("Was the second payment a **duplicate**? A person writes a **rule**; a **model** learns from "
                        "2,000 labelled payments. Both are scored on **1,000 payments they never saw**.")
            with gr.Row():
                rm = gr.Slider(1, 120, value=10, step=1, label="The rule: within this many minutes")
                rs = gr.Checkbox(True, label="…and the same amount")
            with gr.Row():
                rb = gr.Button("Run the rule", variant="primary")
                lb = gr.Button("Train the model", variant="primary")
            rh = gr.HTML()
            rt = gr.Dataframe(label="Rule vs model on 1,000 new payments", wrap=True)
            rw = gr.Dataframe(label="What the model learned (its weights)")
            rl = gr.Plot(label="The loss while it trained")
            rp = gr.Dataframe(label="John, Rahul and Meera", wrap=True)
            rb.click(rule_view, [rm, rs], [rh, rt, rp])
            lb.click(model_view, [rm, rs], [rh, rt, rw, rl, rp])
        with gr.Tab("📉 How a model learns"):
            gr.Markdown("Learning = **guess, measure how wrong (the loss), nudge the weights downhill, repeat**. Here "
                        "is one weight and its loss: a bowl with the bottom at w = 3. The **learning rate** is how big "
                        "each nudge is.")
            with gr.Row():
                dl = gr.Slider(0.01, 1.1, value=0.05, step=0.01, label="Learning rate")
                ds = gr.Slider(1, 40, value=12, step=1, label="Steps")
            db = gr.Button("Roll the ball", variant="primary")
            dh = gr.HTML()
            dp = gr.Plot(label="The path")
            dt = gr.Dataframe(label="Every step")
            db.click(descend_view, [dl, ds], [dh, dt, dp])
        with gr.Tab("🎯 Memorise or understand?"):
            gr.Markdown("Predict next month's **electricity bill** from the temperature, from **12 months** of one "
                        "customer's bills. A more **wiggly** curve fits those 12 better. Does it predict **new** months "
                        "better?")
            od = gr.Slider(1, 11, value=1, step=1, label="Wiggliness (polynomial degree)")
            ob = gr.Button("Fit the curve", variant="primary")
            oh = gr.HTML()
            op = gr.Plot(label="The curve")
            ot = gr.Dataframe(label="Error on the months it saw vs new months")
            ob.click(overfit_view, od, [oh, ot, op])
        with gr.Tab("🕸️ Deep learning"):
            gr.Markdown("Flag **unusual card payments** from two numbers: the hour, and the amount compared with what "
                        "the customer usually spends. Normal ones sit in the middle; unusual ones all around. A "
                        "**straight line** can't draw that. **Hidden neurons** can.")
            nh = gr.Dropdown([0, 2, 4, 16], value=0, label="Hidden neurons (0 = just a straight line)")
            nb = gr.Button("Train the network", variant="primary")
            nhd = gr.HTML()
            npl = gr.Plot(label="What it learned")
            nt = gr.Dataframe(label="Every size")
            nb.click(neural_view, nh, [nhd, nt, npl])
        with gr.Tab("🔤 Words to numbers"):
            gr.Markdown("A model can't read letters: text is cut into **tokens**, and each token becomes a list of "
                        "numbers, an **embedding**, where similar meanings sit close together. (A toy tokenizer and "
                        "hand-made embeddings: real ones are learned from data.)")
            wt = gr.Textbox("I was charged twice for my electricity bill: ₹2,340!", label="Your text")
            wb = gr.Button("Count the tokens", variant="primary")
            wo = gr.HTML()
            ww = gr.Dropdown(W.WORDS, value="debit", label="A word")
            wsb = gr.Button("Find similar words", variant="primary")
            wsh = gr.HTML()
            wsp = gr.Plot(label="The word map")
            wst = gr.Dataframe(label="Most similar words")
            wv = gr.Dataframe(label="Its embedding (the seven numbers)")
            wb.click(tokens_view, wt, wo)
            wsb.click(similar_view, ww, [wsh, wst, wv, wsp])
        with gr.Tab("✍️ Next word"):
            gr.Markdown("A **language model** predicts the next word from the ones before it. This one learned from "
                        "51 invented help-desk sentences by counting. An LLM does the same job with a neural network, "
                        "billions of numbers and thousands of tokens of context.")
            xt = gr.Textbox("your refund", label="Start of the sentence")
            with gr.Row():
                xc = gr.Radio(CONTEXTS, value="2 words", label="How many words it looks back at")
                xtemp = gr.Slider(0.1, 2.0, value=1.0, step=0.1, label="Temperature")
                xs = gr.Slider(0, 20, value=0, step=1, label="Random seed")
            with gr.Row():
                xb = gr.Button("Predict the next word", variant="primary")
                xw = gr.Button("Write a sentence", variant="primary")
            xh = gr.HTML()
            xtab = gr.Dataframe(label="Its guesses for the next word")
            xo = gr.HTML()
            xb.click(next_view, [xt, xc], [xh, xtab])
            xw.click(write_view, [xt, xc, xtemp, xs], xo)
        gr.Markdown("<sub>ExampleBank, John, Rahul, Meera and every payment, bill and help-desk reply here are invented "
                    "for teaching. The tokenizer and the embeddings are small hand-made versions of what real models "
                    "learn; the learning, the neural network and the next-word model are real code, run in your "
                    "browser's session.</sub>")
    return demo


def launch(share: bool | None = None, port: int | None = None, **kw):
    """Start the playground. In Colab, share=True by default and a public link is printed."""
    import gradio as gr
    demo = build_ui()
    if os.environ.get("LLMLAB_NO_LAUNCH") == "1":        # CI: build the app to test it, don't serve it
        print("Playground built (not launched: LLMLAB_NO_LAUNCH=1).")
        return demo
    if share is None:
        share = "google.colab" in sys.modules
    from llmlab.guide import HEAD
    demo.launch(share=share, server_port=port, prevent_thread_lock=True, css=CSS, head=HEAD,
                theme=gr.themes.Soft(), quiet=True, **kw)
    if not share:
        print(f"Playground running at http://127.0.0.1:{port or os.environ.get('GRADIO_SERVER_PORT', 7860)}")
    return demo
