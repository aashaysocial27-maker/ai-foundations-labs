"""Track 0 · Start Here: from AI to LLMs (notebook source)."""
from nbcommon import SETUP, code, colab_badge, md

NAME = "00_start_here"

CELLS = [
    md(f"""
# Track 0 · Start Here: from AI to LLMs
### One lesson that connects AI, machine learning, deep learning and large language models

{colab_badge(NAME)}

Before the tracks on LLMs, RAG, agents and the rest, one question needs a clear answer: **what are these things, and how
do they fit together?** People use "AI", "ML", "deep learning", "generative AI" and "LLM" as if they meant the same
thing. They don't. They fit inside each other, like circles:

**AI ⊃ machine learning ⊃ deep learning ⊃ generative AI ⊃ LLMs**

In this lesson you build a tiny version of each circle yourself, on one running example: **ExampleBank** (a made-up
bank; the people and payments here are invented too). Its customers sometimes get charged twice, and the bank wants to
spot those duplicate payments.

| Part | What you do | The idea it teaches |
|---|---|---|
| 1 | The map | The five circles, and what each adds |
| 2 | Meet Asha, Rahul and Meera | Data: examples with the right answer |
| 3 | Write a rule | AI before learning: people write the rules |
| 4 | Let it learn | Machine learning: the computer finds the rule |
| 5 | How it learns | Loss, gradient descent, learning rate |
| 6 | Memorise or understand? | Overfitting, and why we test on new data |
| 7 | Deep learning | Layers of neurons that draw curved lines |
| 8 | Words to numbers | Tokens and embeddings |
| 9 | Guess the next word | What an LLM does, and why it can make things up |
| 10 | Where each track fits | The roadmap, the glossary, a quiz and the playground |

Everything runs on your computer or in Colab: **no API key, no cost**. Three cells have a ✏️: you write one line, and
a checker tells you at once whether it's right.
"""),
    code(SETUP),

    # ------------------------------------------------------------------ Part 1
    md("""
## Part 1 · The map

Five circles, each inside the one before:

- **AI**: any computer system that does something we'd call smart. Even hand-written rules count.
- **Machine learning (ML)**: AI that *learns* its rules from examples instead of being told them.
- **Deep learning**: ML with many layers of simple "neurons", which can learn very complicated patterns.
- **Generative AI**: deep learning that *makes* new things: text, images, sound.
- **LLMs** (large language models): generative AI for text, trained to guess the next word.

So every LLM is generative AI, deep learning, ML and AI, all at once. Not every AI is an LLM.
"""),
    code('''from foundlab import roadmap   # What: The lesson's map of the field. Why: one table to come back to whenever a word is confusing.
roadmap.circles()   # What: Show the five circles and what each means at ExampleBank. Why: the whole lesson walks inward through them.'''),

    # ------------------------------------------------------------------ Part 2
    md("""
## Part 2 · Meet Asha, Rahul and Meera

Three customers each paid twice. Only two of them were charged twice by mistake:

- **Asha** paid her electricity bill, the page timed out, and she pressed Pay again 4 minutes later.
- **Rahul** bought two coffees a minute apart: one for a friend. Not a mistake.
- **Meera**'s page timed out too; she paid again 25 minutes later, and the bill had gone up by ₹12 in between.

The bank also has **2,000 past payment pairs** where someone already checked the answer (`duplicate` is 1 or 0). Data
with the right answers is what machine learning learns from. It's called **labelled data**.
"""),
    code('''from foundlab import data   # What: ExampleBank's invented payments. Why: every part of the lesson uses them.
data.PEOPLE   # What: Show the three customers. Why: keep them in mind; every detector we build gets tested on them.'''),
    code('''train = data.payments("train")   # What: 2,000 past payment pairs with the right answer. Why: the examples a model learns from.
test = data.payments("test")   # What: 1,000 different pairs, kept aside. Why: we judge every detector on payments it never saw.
print(len(train), "to learn from,", len(test), "to test on;", round(100 * train.duplicate.mean()), "% are duplicates")
# What: Count them and the share of real duplicates. Why: know the data before building anything on it.
train.head()   # What: Show the first five pairs. Why: see the columns a detector can use.'''),

    # ------------------------------------------------------------------ Part 3
    md("""
## Part 3 · Write a rule (AI before learning)

The oldest kind of AI: a person writes the rule. A sensible one: *"if the same amount is paid twice within 10 minutes,
it's a duplicate."* Let's see how it does on the 1,000 test payments.

Four numbers matter: **caught** (duplicates it flagged), **missed**, **false alarms** (honest payments it flagged),
and the two percentages people quote: **precision** (of what it flagged, how much was right) and **recall** (of the
real duplicates, how many it caught).
"""),
    code('''from foundlab import rules   # What: The hand-written rule and the scorer. Why: a baseline every smarter method must beat.
flagged = rules.apply(test, minutes=10, same_amount=True)   # What: Run the rule on every test pair. Why: see what it flags.
rules.score(flagged, test.duplicate)   # What: Compare its flags with the right answers. Why: numbers, not impressions.'''),
    md("""
It catches only about **half** the duplicates, and raises over a hundred false alarms. Meera slips through (25 minutes,
₹12 more), and Rahul gets flagged. You could keep adding rules (*"unless it's coffee…"*, *"or within 1% if there was
a timeout…"*), but the list never ends, and each rule breaks a case the last one fixed.

**This is why machine learning exists:** when the rules are too many or too subtle to write, let the computer find
them in examples.
"""),

    # ------------------------------------------------------------------ Part 4
    md("""
## Part 4 · Let it learn (machine learning)

We give the model a few **features**, simple facts about each pair: is the amount within 1%, how many minutes apart,
was there a timeout, is it a bill, is it food. The model learns one **weight** per feature: how much that fact pushes
towards "duplicate". Nobody tells it the weights; it finds them in the 2,000 examples.
"""),
    code('''from foundlab import learn   # What: A small learning model (logistic regression), written in plain numpy. Why: nothing hidden.
model = learn.train(train)   # What: Learn the weights from the 2,000 labelled pairs. Why: this is the "learning" in machine learning.
model.weights()   # What: Show what it learned. Why: a minus means "less likely a duplicate", a plus means "more likely".'''),
    code('''rules.score(model.predict(test), test.duplicate)   # What: Score the model on the same 1,000 new pairs. Why: a fair race against the rule.'''),
    code('''people = data.PEOPLE.copy()   # What: A copy of the three customers. Why: we add the model's answer next to theirs.
people["model: chance it's a duplicate"] = model.prob(people).round(2)   # What: The model's probability for each. Why: see if it got them right.
people[["person", "duplicate", "model: chance it's a duplicate"]]   # What: The right answer next to the model's. Why: Asha and Meera high, Rahul low.'''),
    md("""
Recall jumps from about 49% to about 94%, and false alarms drop from over a hundred to a handful. The model learned
things nobody wrote down: *minutes apart matters most, bills and timeouts matter, coffee doesn't count*.

### ✏️ Your turn: how the model turns features into a probability

For one payment, the model multiplies each feature by its weight, adds them up, adds a bias `b`, and squashes the
total into 0–1 with the **sigmoid** function: `sigmoid(z) = 1 / (1 + e^(−z))`. Write it.
"""),
    code('''import numpy as np   # What: numpy, for arrays of numbers. Why: features and weights are lists of numbers.
from foundlab import exercises   # What: The checkers for the ✏️ cells. Why: instant feedback on your line of code.

def predict(x, w, b):
    # What: The model's chance that a payment is a duplicate. Why: this one line is the whole prediction step.
    return 1 / (1 + np.exp(-(np.dot(x, w) + b)))   # What: sigmoid of (features · weights + bias). Why: any total becomes a 0–1 chance.

exercises.check_predict(predict)   # What: Test it on four cases. Why: you know right away if it's correct.''',
         '''import numpy as np   # What: numpy, for arrays of numbers. Why: features and weights are lists of numbers.
from foundlab import exercises   # What: The checkers for the ✏️ cells. Why: instant feedback on your line of code.

def predict(x, w, b):
    # What: The model's chance that a payment is a duplicate. Why: this one line is the whole prediction step.
    # ✏️ TODO: return sigmoid(x · w + b). Hint: np.dot(x, w) does the multiply-and-add; np.exp(-z) is e to the −z.
    raise NotImplementedError

exercises.check_predict(predict)   # What: Test it on four cases. Why: you know right away if it's correct.'''),

    # ------------------------------------------------------------------ Part 5
    md("""
## Part 5 · How it learns: loss and gradient descent

How did the model find its weights? It started with all weights at zero and repeated three steps:

1. **Predict** every training example.
2. Measure how wrong it was: the **loss**. One number, smaller is better.
3. Nudge each weight a little in the direction that makes the loss smaller: **gradient descent**.

Picture a ball rolling down a bowl. The bowl is the loss; the bottom is the best weight. The size of each step is the
**learning rate**: too small and it takes forever, too big and it jumps over the bottom and flies off.
"""),
    code('''fig, ax = plt.subplots(figsize=(6, 3))   # What: A small chart. Why: the loss is easiest to judge by its shape.
ax.plot(model.losses)   # What: The loss after each training step. Why: it should fall fast, then flatten.
ax.set_xlabel("training step"); ax.set_ylabel("loss (how wrong)"); plt.show()   # What: Label and draw it. Why: a chart without labels is a puzzle.'''),
    code('''for lr in (0.05, 0.3, 1.05):
    # What: Roll the ball with three learning rates. Why: see slow, just right and too big side by side.
    path = learn.descend(lr, steps=12)   # What: Twelve steps down the bowl, loss = (w − 3)² + 1. Why: a bowl small enough to follow by eye.
    print(f"learning rate {lr}: w after 12 steps = {path.w.iloc[-1]:.2f}, loss = {path.loss.iloc[-1]:.2f}  (best: w = 3, loss = 1)")
    # What: Where it ended up. Why: 0.05 is still on the way, 0.3 arrives, 1.05 blows up.'''),
    md("""
### ✏️ Your turn: one step downhill

For the bowl `loss = (w − 3)² + 1`, the slope at `w` is `2 × (w − 3)`. One step of gradient descent moves `w` against
the slope: `new w = w − learning_rate × slope`. Write that one step.
"""),
    code('''def step(w, lr):
    # What: One step of gradient descent on the bowl. Why: training a model is this step, repeated millions of times.
    return w - lr * 2 * (w - 3)   # What: Move against the slope, scaled by the learning rate. Why: downhill is where the loss shrinks.

exercises.check_step(step)   # What: Test it on four cases. Why: you know right away if it's correct.''',
         '''def step(w, lr):
    # What: One step of gradient descent on the bowl. Why: training a model is this step, repeated millions of times.
    # ✏️ TODO: return w minus lr times the slope, where the slope is 2 * (w - 3).
    raise NotImplementedError

exercises.check_step(step)   # What: Test it on four cases. Why: you know right away if it's correct.'''),

    # ------------------------------------------------------------------ Part 6
    md("""
## Part 6 · Memorise or understand? (overfitting)

A model can do brilliantly on the examples it learned from and badly on new ones. That's **overfitting**: it memorised
instead of learning the pattern.

The example: guess a month's electricity bill from the average temperature. We have only 12 months. We fit curves of
growing "wiggliness" (polynomial degree) and measure the error twice: on the 12 months it saw, and on 60 new months.
"""),
    code('''from foundlab import overfit   # What: The electricity-bill curves. Why: overfitting is easiest to see on a chart.
overfit.table()   # What: Error on seen months vs new months for five wiggliness levels. Why: find where the two errors split apart.'''),
    code('''fig, axes = plt.subplots(1, 3, figsize=(13, 3.2), sharey=True)   # What: Three charts side by side. Why: compare too simple, right and memorised.
for ax, degree in zip(axes, (1, 2, 11)):
    # What: Fit and draw one curve per chart. Why: a straight line, a gentle curve, and one that goes through every point.
    f = overfit.fit(degree)   # What: Fit a curve of this wiggliness to the 12 months. Why: then compare it with the 60 new ones.
    ax.scatter(f["test"]["temperature °C"], f["test"]["bill ₹"], s=8, c="#94a3b8", label="60 new months")   # What: The new months, in grey. Why: the curve never saw these.
    ax.scatter(f["train"]["temperature °C"], f["train"]["bill ₹"], s=25, c="#2563eb", label="12 months it saw")   # What: The months it learned from. Why: see how close the curve hugs them.
    ax.plot(f["curve"]["temperature °C"], f["curve"]["predicted bill ₹"].clip(0, 6000), c="#b91c1c")   # What: The fitted curve, in red. Why: its shape tells the story (cut off at ₹6,000 so it stays on the page).
    ax.set_title(f"degree {degree}"); ax.set_ylim(0, 4500)   # What: Title and a fixed height. Why: the memorised curve shoots off the chart.
axes[0].legend(fontsize=8); plt.show()   # What: One legend, then draw. Why: the colours mean the same in all three.'''),
    md("""
Degree 11 goes through **every** month it saw (error ₹0), and is wildly wrong on new months. That's why every serious
team keeps a **test set** the model never trains on, as we did with the 1,000 payments. You'll meet this again in the
Evals track: *never grade a model on its own homework.*
"""),

    # ------------------------------------------------------------------ Part 7
    md("""
## Part 7 · Deep learning: layers that draw curves

The duplicate model was one layer: it can only draw a **straight line** between "yes" and "no". Some problems need a
curved line. Here: card payments by hour of day and by how big they are compared with the customer's usual. Normal
payments sit in the middle; unusual ones are around the edge, in every direction. No straight line separates them.

A **neural network** adds a **hidden layer** of simple neurons between the input and the answer. Each neuron draws its
own straight line; together they can draw a curve. More layers, stacked deep, is **deep learning**.
"""),
    code('''from foundlab import neural   # What: A tiny neural network in plain numpy. Why: see deep learning without a big library.
neural.compare()   # What: Train networks with 0, 2, 4 and 16 hidden neurons. Why: watch accuracy climb as it can draw more shapes.'''),
    code('''cards = neural.card_payments()   # What: The 600 card payments. Why: draw what the 4-neuron network learned.
net = neural.Net(hidden=4).fit(cards)   # What: Train a network with one hidden layer of 4 neurons. Why: enough to draw a closed curve.
g = net.grid(120)   # What: Ask it about every point on a 120 × 120 grid. Why: colour the map by its answer.
xs, ys = g["hour"].values.reshape(120, 120), g["amount vs usual"].values.reshape(120, 120)   # What: The grid as two 2D arrays. Why: the shape the contour chart needs.
zs = g["p(unusual)"].values.reshape(120, 120)   # What: Its chance of "unusual" at each grid point. Why: above 0.5 means it says unusual.
fig, ax = plt.subplots(figsize=(6, 4))   # What: One chart. Why: the curve it learned is the point.
ax.contourf(xs, ys, zs > 0.5, levels=[-0.5, 0.5, 1.5], colors=["#dcfce7", "#fee2e2"])   # What: Green where it says normal, red where unusual. Why: shows the curve.
ax.scatter(cards.hour, cards["amount vs usual"], c=cards.unusual.map({0: "#15803d", 1: "#b91c1c"}), s=6)   # What: The real payments. Why: check it against the colours.
ax.set_yscale("log"); ax.set_xlabel("hour of the day"); ax.set_ylabel("amount ÷ usual"); plt.show()
# What: Log scale, labels, draw. Why: "half as big" and "twice as big" sit the same distance from normal.
print(f"accuracy: {net.accuracy(cards)}%")   # What: How often it's right. Why: a straight line can't do much better than chance here.'''),
    md("""
Image recognition, speech, translation and LLMs are all deep learning: the same idea, with millions or billions of
neurons instead of 4.
"""),

    # ------------------------------------------------------------------ Part 8
    md("""
## Part 8 · Words to numbers: tokens and embeddings

A neural network only does arithmetic, so text must become numbers first. Two steps:

1. **Tokens**: the text is cut into pieces from a fixed list. Common words are one piece; rare words are cut into several.
   Models charge, and have limits, **per token**, not per word.
2. **Embeddings**: each token becomes a list of numbers, a point in space, where similar meanings land close together.
"""),
    code('''from foundlab import words   # What: A toy tokenizer and hand-made embeddings. Why: small enough to read, same idea as the real thing.
print(words.tokens("My money was taken twice from my account"))   # What: Cut an English sentence into tokens. Why: "taken" isn't in the list, so it's split.
print(words.count("My money was taken twice from my account"))   # What: Count characters, words and tokens. Why: tokens are what you pay for.
print(words.count("मेरे खाते से दो बार पैसे कटे"))   # What: The same complaint in Hindi. Why: fewer words, but far more tokens.'''),
    md("""
The Hindi sentence has fewer words and far more tokens, because the toy list (like many real ones) was built mostly
from English. Same meaning, higher bill, less room in the context. You'll see this in the LLM track.

Now embeddings. Each word here is 7 numbers: how much it's about money, something going wrong, time, food, travel,
feelings, energy. Words with similar meanings point the same way, and **cosine similarity** measures that: 1 means
the same direction, 0 means unrelated.
"""),
    code('''words.nearest("refund")   # What: The words closest in meaning to "refund". Why: money words come first, coffee doesn't.'''),
    md("""
### ✏️ Your turn: cosine similarity

`cosine(a, b) = (a · b) / (|a| × |b|)`: the dot product divided by both lengths. This one formula is how search finds
"similar" documents in the RAG track.
"""),
    code('''def cosine(a, b):
    # What: How closely two embeddings point the same way. Why: close meaning = close direction.
    a, b = np.asarray(a, float), np.asarray(b, float)   # What: Turn lists into numpy arrays. Why: so @ and norm work.
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))   # What: Dot product over the two lengths. Why: removes length, keeps direction.

exercises.check_cosine(cosine)   # What: Test it on four cases. Why: you know right away if it's correct.''',
         '''def cosine(a, b):
    # What: How closely two embeddings point the same way. Why: close meaning = close direction.
    a, b = np.asarray(a, float), np.asarray(b, float)   # What: Turn lists into numpy arrays. Why: so @ and norm work.
    # ✏️ TODO: return a @ b divided by (np.linalg.norm(a) * np.linalg.norm(b)), as a float.
    raise NotImplementedError

exercises.check_cosine(cosine)   # What: Test it on four cases. Why: you know right away if it's correct.'''),
    code('''m2 = words.map2d()   # What: Squash the 7 numbers per word down to 2. Why: so we can draw them on a page.
fig, ax = plt.subplots(figsize=(7, 4.5))   # What: One chart. Why: see the meaning clusters.
ax.scatter(m2.x, m2.y, s=10, c="#64748b")   # What: One dot per word. Why: groups of dots are groups of meaning.
for r in m2.itertuples():
    # What: Write each word next to its dot. Why: a dot without a name means nothing.
    ax.annotate(r.word, (r.x, r.y), fontsize=8)   # What: The word's label. Why: spot the money, food and feelings groups.
ax.set_xticks([]); ax.set_yticks([]); plt.show()   # What: Hide the axis numbers, then draw. Why: only distances matter, not the values.'''),

    # ------------------------------------------------------------------ Part 9
    md("""
## Part 9 · Guess the next word (what an LLM does)

An LLM does one thing: given the text so far, **guess the next token**. Then it adds that token and guesses again.
Everything it writes is built this way, one token at a time.

We build the simplest possible version: count, in ExampleBank's help-desk replies (51 invented sentences), which word
follows which. It "looks back" at 1, 2 or 3 words. A real LLM looks back at thousands of tokens and has billions of
weights instead of a few hundred counts, but the job is the same.
"""),
    code('''from foundlab import nextword   # What: A tiny next-word model built by counting. Why: the LLM idea with nothing hidden.
nextword.how_much_learned()   # What: How many contexts and counts each version stores. Why: looking further back needs more memory.'''),
    code('''two = nextword.NGram(2)   # What: A model that looks back 2 words. Why: enough to write sentences that sound right.
two.next_words("your refund")   # What: Its probabilities for the word after "your refund". Why: an LLM picks from a list exactly like this.'''),
    code('''for context in (1, 2, 3):
    # What: Write a sentence with each version. Why: see how looking further back makes it more fluent.
    print(context, "word(s):", nextword.NGram(context).generate("your refund", words=14, temperature=1.0, seed=0))
    # What: Start from "your refund" and keep adding the next word. Why: this is how every LLM writes, one token at a time.'''),
    md("""
With 1 word of context it writes nonsense (*"your refund has been blocked for waiting"*). With 2 or 3 it writes
*"your refund was sent today."* It sounds right, and it's **made up**: the model has never seen Asha's refund. It
only knows which words usually follow which, and that sentence was common in its training text. Stating something
fluent that nobody checked is a **hallucination**, and LLMs do it for the same reason: they're trained to sound likely,
not to be true. Fixing that, by giving the model the right text to read, is what the RAG track is about.

**Temperature** controls how adventurous the guessing is: 0 always picks the most likely word; higher values pick less
likely ones more often. Try it in the playground.
"""),

    # ------------------------------------------------------------------ Part 10
    md("""
## Part 10 · Where each track fits

You've now built a tiny version of every circle. Each track that follows goes deep on one question:
"""),
    code('''roadmap.tracks()   # What: Tracks 0 to 8 and the question each answers. Why: know where you're going next.'''),
    code('''roadmap.bridges()   # What: How each idea from this lesson shows up again later. Why: the connections are the point of Track 0.'''),
    code('''roadmap.glossary()   # What: The 28 words from this lesson in one line each. Why: a page to come back to.'''),
    md("""
## Quick check

Ten questions. Answer with letters, e.g. `quiz.check("a b c d a b c d a b")`.
"""),
    code('''from foundlab import quiz   # What: Load the quiz. Why: ten quick questions show whether the key ideas stuck.
quiz.show()   # What: Print the questions. Why: answer them before you look at the solutions.'''),
    code('''quiz.check(quiz.answers())   # What: Mark the right answers. Why: each comes with its explanation.''',
         '''quiz.check("")   # ✏️ your answers, e.g. "a b c d a b c d a b"
# What: Mark your answers. Why: each one comes back with an explanation.'''),
    md("""
## See it in the playground

The **Start Here Playground** shows everything in this lesson with buttons instead of code: the map, rule vs model, the
ball rolling downhill, overfitting, the neural network, tokens and embeddings, and next-word guessing. In Colab the cell
prints a public link you can share (it works while this notebook runs).
"""),
    code('''from foundlab.playground import launch   # What: Load the playground. Why: try every idea with sliders and buttons.
app = launch()   # What: Start it. Why: in Colab it prints a link you can share for this session.
# To stop the app when you're done, run: app.close()'''),
    md("""
## What you take with you

- **AI** is the big circle; **ML** learns rules from examples; **deep learning** stacks layers to learn curves;
  **generative AI** makes new things; **LLMs** make text by guessing the next token.
- Learning = predict, measure the loss, step downhill. The learning rate sets the step size.
- Always test on data the model never saw, or you can't tell memorising from understanding.
- Text becomes **tokens** (you pay per token) and **embeddings** (similar meaning, nearby points).
- LLMs write what is *likely*, not what is *true*. The tracks that follow are about making them useful anyway.

Next: **Track 1 · LLM Concepts**.
"""),
]
