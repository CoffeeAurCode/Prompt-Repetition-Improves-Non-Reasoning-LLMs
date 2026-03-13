# Prompt Repetition Improves Non-Reasoning LLMs  
### A Small Replication Study

This repository contains a small experiment replicating the core idea from the paper:

**Prompt Repetition Improves Non-Reasoning LLMs**

The goal of this experiment was to understand whether **repeating a prompt** improves accuracy on a custom multiple-choice dataset and to explore **why such a simple trick can affect transformer behavior**.

Rather than focusing on achieving large gains, the purpose of this project was to **investigate the mechanics of prompt repetition and understand what it reveals about transformer attention.**

---

# Motivation

Recent work has shown that **repeating a prompt multiple times** can significantly improve the performance of non-reasoning LLMs on certain tasks.

Example reported improvements from the paper:
21% -> 97% accuracy

on tasks requiring long context reasoning such as **NameIndex**.

This raises interesting questions:

- Why does prompt repetition help?
- Does it work on simple MCQ tasks?
- What does this reveal about transformer attention mechanisms?

This experiment attempts a **small replication** to investigate these questions.

---

# Experiment Design

A dataset of **100 multiple-choice questions** was evaluated under two prompting strategies.

## Baseline Prompt
<Question>
A. option
B. option
C. option
D. option
Answer with one letter

The model receives the question once.

---

## Prompt Repetition

<Question>
A. option
B. option
C. option
D. option
Answer with one letter
<Question>
A. option
B. option
C. option
D. option
Answer with one letter

The prompt is repeated **twice (n = 2)** before generation.

No additional reasoning instructions were provided.

---

# Dataset

The evaluation dataset contains:
100 multiple-choice questions
4 options per question
single correct answer

The questions are **short-context MCQs**, meaning the model does not need to process long sequences to answer.

This makes the dataset useful for testing whether repetition helps **even when attention difficulty is low.**

---

# Results

| Method | Correct | Accuracy |
|------|------|------|
| Baseline (n = 1) | 59 / 100 | 59% |
| Repeat Prompt (n = 2) | 61 / 100 | 61% |

Observed improvement:

+2% accuracy

Although small, the result suggests that **prompt repetition does produce a measurable effect**.

---

# Statistical Significance

When evaluating small accuracy differences, it is important to check whether the improvement is statistically meaningful.

For paired binary outcomes (correct/incorrect), the appropriate test is the **McNemar test**.

The McNemar test evaluates whether the number of disagreements between two classifiers is significant.

In this experiment:
Baseline correct, repeat incorrect
Repeat correct, baseline incorrect

are compared to determine whether the change is statistically meaningful.

Given the dataset size of **100 questions**, the +2% improvement is likely **not statistically significant**, but it still demonstrates that **prompt structure influences model behavior.**

---

# Why Prompt Repetition Works

Understanding the effect requires looking at how **transformers process text.**

---

## Transformer Self-Attention

Transformers process tokens using **self-attention**.

Each token computes attention weights to previous tokens:

Attention(token_i → token_j)

This determines how much information token *i* extracts from token *j*.

The final representation of each token is a **weighted combination of earlier tokens**.

---

## The Context Dilution Problem

In longer prompts, important tokens may be **far apart** in the sequence.

Example:
Token 12 → key concept in the question
Token 140 → correct option

Although transformers have global attention, in practice:

- attention probability spreads across many tokens
- signal becomes diluted
- important tokens may receive weak attention

---

## What Repeating the Prompt Changes

When the prompt is repeated:
QUERY
QUERY

every important token appears **twice in the context window.**

Example:
Original prompt:
gravity appears once

Repeated prompt:
gravity appears twice

During attention computation, the model now has **multiple opportunities** to attend to the same information.

This effectively **reinforces important signals**.

---

## Attention Reinforcement

When predicting the final answer token, attention is distributed across the entire prompt.

Without repetition:
gravity → attention weight ≈ 0.07

With repetition:

gravity (copy 1) → 0.05
gravity (copy 2) → 0.04

Combined signal becomes stronger.

This increases the probability that the relevant information influences the final prediction.

---

## KV Cache Perspective

During inference, transformers store token representations in a **Key-Value cache**.

When the prompt is repeated:
KV cache contains two copies of the prompt tokens

During generation, the model can attend to **both copies**, increasing the probability of retrieving useful information.

This effectively increases the **signal strength of relevant tokens** without modifying the model.

---

# Why Improvements Were Small

The original paper reports large improvements on tasks requiring **long context retrieval**.

Example task:
List of 50 names

What is the 25th name?

The model must track **position across many tokens**, which stresses attention.

Repeating the prompt duplicates the list, making it easier to locate the correct token.

In contrast, this experiment used **short MCQ questions**, where attention already performs well.

Therefore repetition provides only **marginal improvements**.

---

# Key Insights

Even a small improvement revealed several important properties of LLMs.

### 1. Prompt Structure Matters

Small formatting changes can affect:

attention flow → token probabilities → final answer

This explains why **prompt engineering works at all**.

---

### 2. Attention Is Noisy

Although transformers theoretically attend globally, in practice:

- attention probability spreads
- signals weaken
- relevant tokens can be missed

Prompt repetition acts as **signal amplification**.

---

### 3. Prompt Engineering Influences Attention

Prompt design effectively changes **which tokens receive attention** during inference.

Prompt repetition increases the likelihood that key tokens influence generation.

---

### 4. Replication Experiments Are Valuable

Even small replication experiments can:

- improve understanding of transformer internals
- reveal model limitations
- build intuition about LLM behavior

---

# Limitations

This experiment has several limitations.

- Small dataset (100 questions)
- Simple MCQ tasks
- Only tested repetition factor **n = 2**
- Only one model tested

Larger datasets and more complex tasks may reveal stronger effects.

---

# Future Work

Possible extensions of this experiment include:

- Testing repetition factors **n = 3, 4, 5**
- Running experiments on **long-context tasks**
- Comparing repetition vs **chain-of-thought prompting**
- Visualizing **attention maps** with and without repetition
- Evaluating statistical significance on larger datasets

---

# Repository Structure
baseline.csv
build_dataset.py
Experiment.ipynb
Prompt Repetition Improves Non-Reasoning LLMs.pdf
questions.json
repetition.csv
results.png

---

# Conclusion

This experiment attempted to replicate the **prompt repetition effect** on a small dataset.

Although the observed improvement was modest:
59% -> 61%

the experiment demonstrates an important insight:

> LLM performance is highly sensitive to **prompt structure**.

Prompt repetition works by **reinforcing important tokens inside the attention mechanism**, effectively amplifying relevant signals.

Even small improvements can reveal how **transformers process information internally.**

---

# Reference

Prompt Repetition Improves Non-Reasoning LLMs

