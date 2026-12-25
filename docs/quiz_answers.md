# Quick check: answers and explanations

1. Which is the right order, from the biggest idea to the most specific?
   **c) AI ⊃ machine learning ⊃ deep learning ⊃ generative AI ⊃ LLMs**. Each circle sits inside the one before: every LLM is deep learning, every deep-learning model is ML, all ML is AI.

2. ExampleBank's rule flags Rahul's two ₹180 coffees as a duplicate. What does the learned model do differently?
   **a) It learned from examples that food bought twice, with no error first, is usually on purpose**. The rule only knows what its writer put in it. The model learned the pattern from 2,000 labelled payments.

3. What is 'the loss' while a model trains?
   **b) One number saying how wrong the model's answers are on the training examples**. Training is: guess, measure the loss, nudge the weights downhill, repeat.

4. The learning rate is set too high. What happens?
   **d) Each step overshoots the bottom, and the loss can grow instead of shrink**. 1.05 on the bowl: the ball bounces out further every step.

5. A curve passes exactly through all 12 months it was shown, and misses new months by thousands. This is…
   **b) Overfitting: it memorised the examples instead of learning the pattern**. That's why you always score a model on data it never saw: the test set. Track 5 is built on this.

6. Why can't a straight line tell normal card payments from unusual ones here?
   **c) Normal payments sit in the middle and unusual ones all around them; one line can't draw a circle**. A hidden layer of neurons lets the network bend its boundary: 63% → 92%.

7. What is a token?
   **a) A piece of text the model reads or writes: a word, part of a word, or a symbol**. 'Unbelievable' is four toy tokens. Text in Hindi or Marathi often takes more tokens than English.

8. Two words have embeddings that point in almost the same direction. What does that say?
   **d) They're used with similar meanings**. 'debit' sits next to 'charge' and far from 'holiday'. Track 2 searches by meaning this way.

9. At its core, what does an LLM do?
   **b) Predicts the next token, again and again**. Everything else (chat, code, summaries) is built on that one skill, learned at enormous scale.

10. The toy model writes 'your refund was sent today' for John. Why can't you trust it?
   **c) It continues patterns from its training text; it has never seen John's account**. Fluent isn't true. Give it the right facts (Track 2, RAG) and check it (Track 5, Evals).

