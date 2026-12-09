"""The map: how AI, ML, deep learning, generative AI and LLMs nest, what each later track adds, and the words used."""
from __future__ import annotations

import pandas as pd

CIRCLES = [  # outermost first
    ("Artificial intelligence (AI)", "Any computer system doing something we'd call intelligent, by rules or by learning.",
     "A rule: flag a second payment to the same merchant, same amount, within 10 minutes."),
    ("Machine learning (ML)", "AI that learns its behaviour from examples instead of rules a person writes.",
     "A model that learned from 2,000 past payments which ones were duplicates."),
    ("Deep learning", "ML with neural networks: layers of simple units that learn their own features.",
     "A network that spots unusual card payments from the hour and the amount."),
    ("Generative AI", "Deep learning that makes new content: text, images, audio, code.",
     "Drafting a reply to Asha's complaint."),
    ("Large language models (LLMs)", "Generative AI for text: predict the next token, trained on enormous amounts of text.",
     "The ExampleBank assistant that reads Asha's message and answers her."),
]

TRACKS = [
    (0, "Start Here", "What AI, ML, deep learning and LLMs are, and how they connect", "this lesson"),
    (1, "LLM Concepts", "What a model does with the text it's given", "tokens, context, sampling, cost"),
    (2, "RAG", "How to give it the right text", "embeddings, search, grounding"),
    (3, "AI System Design", "How to serve it to a million chats a day", "latency, caching, scaling"),
    (4, "AI Agents", "How the assistant stops answering and starts doing", "tools, plans, guardrails"),
    (5, "Evals", "How to prove it all works", "test sets, train vs test, judges"),
    (6, "AI Security", "How to keep it working when someone is trying to break it", "injection, data leaks"),
    (7, "Deployment", "How to change it safely, every week", "releases, monitoring, rollback"),
    (8, "FDE Projects", "Real client problems, end to end", "all of the above, for a client"),
]

# Where each idea from this lesson comes back.
BRIDGES = [
    ("Tokens", "Track 1 counts them: what you pay for, and what fits in the context window."),
    ("Next-token prediction", "Track 1: sampling and temperature; why answers vary."),
    ("Embeddings", "Track 2: search by meaning, to find the right text to give the model."),
    ("Hallucination", "Track 2 grounds answers in real documents; Track 5 measures how often it happens."),
    ("Training vs test data", "Track 5: an eval is a test set the model never trained on."),
    ("Loss and learning", "Track 1, Lab 7: fine-tuning is the same loop on your own examples."),
    ("Neural networks and GPUs", "Track 3 and Project 7: what it costs to serve a big network."),
    ("Rules vs learning", "Track 4 and Track 6: guardrails are rules wrapped around a learned model."),
]

GLOSSARY = [
    ("Algorithm", "A step-by-step recipe a computer follows."),
    ("Rule", "An instruction a person writes: if this, then that."),
    ("Model", "What learning produces: a function from inputs to outputs, with learned numbers inside."),
    ("Feature", "A number describing an example, given to a model (minutes apart, amount, …)."),
    ("Label", "The right answer for a training example (duplicate or not)."),
    ("Training", "Adjusting a model's numbers so its answers match the labels."),
    ("Inference", "Using a trained model on new inputs."),
    ("Parameter / weight", "One of the numbers a model learns. LLMs have billions."),
    ("Loss", "One number saying how wrong the model is. Training makes it smaller."),
    ("Gradient descent", "Learning by nudging every weight a little downhill on the loss, again and again."),
    ("Learning rate", "How big each nudge is. Too small: slow. Too big: it overshoots."),
    ("Overfitting", "Memorising the training examples instead of the pattern: great on old data, bad on new."),
    ("Train / test split", "Keep some examples back, to check the model on data it never saw."),
    ("Precision", "Of the things flagged, how many were right."),
    ("Recall", "Of the things that should be flagged, how many were caught."),
    ("Neural network", "Layers of simple units; each layer's outputs feed the next."),
    ("Deep learning", "Machine learning with neural networks of many layers."),
    ("GPU", "A chip that does many multiplications at once: what training and serving run on."),
    ("Token", "A piece of text a model reads or writes: a word, part of a word, or a symbol."),
    ("Embedding", "A list of numbers standing for a token or text; similar meanings get similar numbers."),
    ("Language model", "A model that predicts the next token from the ones before it."),
    ("LLM", "A large language model: a very big neural network language model."),
    ("Context window", "How many tokens a model can read at once."),
    ("Temperature", "How adventurous the next-token choice is: low picks the likeliest, high surprises."),
    ("Pre-training", "The first, huge stage: learning to predict the next token on vast amounts of text."),
    ("Fine-tuning", "Training a pre-trained model further on smaller, focused examples."),
    ("Hallucination", "A fluent, confident answer that is false."),
    ("Prompt", "Everything sent to the model for one answer."),
]


def circles() -> pd.DataFrame:
    return pd.DataFrame(CIRCLES, columns=["circle", "what it is", "at ExampleBank"])


def tracks() -> pd.DataFrame:
    return pd.DataFrame(TRACKS, columns=["track", "name", "the question it answers", "what you'll meet"])


def bridges() -> pd.DataFrame:
    return pd.DataFrame(BRIDGES, columns=["idea from this lesson", "where it comes back"])


def glossary() -> pd.DataFrame:
    return pd.DataFrame(GLOSSARY, columns=["word", "meaning"])
