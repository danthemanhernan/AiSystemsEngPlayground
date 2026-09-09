# AI Systems Engineering: Modules 0–2 + Lab 1

## What this companion is for

This is a four-session learning plan for the first block of the course. It turns the terse module outlines into a guided sequence that moves from **where an AI system lives**, to **how a transformer mixes information**, to **how a model emits text**, with a runnable first lab in the middle. The module files now contain topic-specific vocabulary, analogies, checkpoints, and step-by-step lab instructions; this guide supplies the cross-module learning arc.

**Recommended rhythm:** 4 sessions × 75–90 minutes, plus 20–30 minutes of optional practice. Keep a notebook with three columns: *concept*, *analogy*, *evidence from the lab*.

### The outcome

By the end, you should be able to trace a factory-assistant request from application to GPU, explain attention without hand-waving, show how text becomes tokens, and predict how decoding settings change model behavior.

## The single mental model: a factory control room

Imagine a factory control room receiving an operator question: “Why did Line 3 stop?”

- The **application** is the operator’s HMI or chat screen.
- The **orchestrator** is the supervisor deciding which checks to run.
- **Tools** are the historian, alarm database, manuals, and PLC tag APIs.
- The **model** is a learned controller: useful, flexible, and not guaranteed to be right.
- The **inference engine** is the runtime that executes the model efficiently.
- The **GPU** is the high-throughput plant floor where the numerical work happens.
- **Evals and observability** are FAT/SAT tests, acceptance criteria, and SPC-style monitoring.

```mermaid
flowchart LR
    A[Operator / app] --> B[Orchestrator]
    B --> C[Model router]
    C --> D[Inference engine]
    D --> E[GPU memory + compute]
    B -. optional tool calls .-> F[Historian, alarms, manuals]
    D --> G[Tokens streamed back]
    G --> A
    F --> B
```

The most important habit is to ask of every layer: **What problem does this layer solve, what breaks at 10× load, and what metric proves it is working?**

---

## Session 1 — Module 0: locate the system before optimizing it

### Learning target

Draw a system boundary and explain the difference between training and inference, latency and throughput, compute-bound and memory-bound work, and deterministic control flow versus probabilistic model behavior.

### 0.1 Start with the request journey

Use this example throughout the session:

> “The pump tripped twice in the last hour. Summarize likely causes and cite the alarm history.”

Trace it as:

1. The app receives text and an identity.
2. The orchestrator decides that alarm history is required.
3. A tool fetches evidence.
4. The model turns the evidence and question into a response.
5. The inference engine runs the model and streams tokens.
6. The app renders the answer and records latency, cost, and success.

### 0.2 Translate the key vocabulary

| AI systems term | Factory/control analogy | Plain-language question |
|---|---|---|
| System boundary | A P&ID or control-loop boundary | What is inside our responsibility? |
| Inference | Running a controller on live signals | How fast can we answer now? |
| Training | Commissioning/tuning from historical runs | How did the behavior get learned? |
| Latency | Time from alarm to operator response | How long does one request take? |
| Throughput | Lots of parts per hour | How many requests/tokens per second? |
| Compute-bound | CPU/GPU arithmetic is the bottleneck | Do we need more math capacity? |
| Memory-bound | Moving weights/state is the bottleneck | Can we move data faster? |
| Probabilistic behavior | A controller with uncertainty | How do we detect and contain bad outputs? |

**Example:** a single long prompt may be compute-heavy during *prefill*. Generating many output tokens may be memory-bandwidth-heavy during *decode*. The right optimization depends on which phase dominates.

### 0.3 Draw a first architecture

On paper, draw five boxes: **user → app → model/runtime → data/tools → evidence-backed answer**. Put a boundary around what you operate. Add three dashboard metrics: p95 latency, cost/request, and answer success rate.

### 0.4 Check for understanding

- If traffic increases 10×, which layer queues first?
- Which parts must be deterministic even if the model is not?
- What is the cheapest acceptable solution for a low-risk FAQ versus a safety-critical trip investigation?

### Session 1 assignment

Write a one-page design note for a factory assistant. Include one non-goal, one failure mode, three metrics, and one fallback when the model or tool is unavailable.

---

## Session 2 — Module 1: attention is selective information routing

### Learning target

Explain tokens, embeddings, Q/K/V, attention weights, residual streams, layer normalization, MLP blocks, and positional information well enough to implement or inspect a small attention block.

### 1.1 The “maintenance meeting” analogy

Each token is a person in a maintenance meeting.

- A **query (Q)** is the question a person is asking: “Which prior fact helps me answer?”
- A **key (K)** is the label on a person’s expertise: “I know about pump trips.”
- A **value (V)** is the actual information they can contribute.
- The attention score is how relevant one person is to another.
- The weighted sum is the updated understanding after listening to the room.

This is a routing analogy, not a claim that the model literally reasons like a meeting. It helps you remember the roles.

### 1.2 From text to vectors

Tokens are discrete IDs. An embedding table maps each ID to a vector:

```text
"pump"  →  [ 0.12, -0.44,  0.91, ... ]
"trip"  →  [-0.18,  0.62,  0.07, ... ]
```

The vector is not a human-readable definition. It is a coordinate in a learned space where useful relationships can be represented.

### 1.3 The attention equation, unpacked

For one head:

```text
scores  = Q Kᵀ / √dₖ
weights = softmax(scores)
output  = weights V
```

- `QKᵀ` compares every question with every key.
- Dividing by `√dₖ` keeps scores from becoming too large.
- `softmax` turns scores into positive weights that sum to 1.
- Multiplying by `V` gathers information according to those weights.

```mermaid
flowchart LR
    X[Token representations] --> Q[Linear projection: Q]
    X --> K[Linear projection: K]
    X --> V[Linear projection: V]
    Q --> S[QKᵀ / √dₖ]
    K --> S
    S --> W[Softmax weights]
    W --> O[Weighted sum of V]
    V --> O
    O --> R[Residual + layer norm]
    R --> M[MLP / feature transformation]
    M --> R2[Residual + layer norm]
```

### 1.4 What the rest of the block contributes

- **Residual connections:** a protected signal path; each sub-block adds an update instead of replacing everything.
- **Layer norm:** keeps activation scales in a workable range.
- **MLP:** transforms each position independently; attention mixes information across positions, while the MLP reshapes features at each position.
- **Positional information:** tells the model that “pump before trip” is not the same sequence as “trip before pump.”
- **Multiple heads:** several learned routing patterns can operate in parallel: local syntax, long-range reference, or domain-specific associations.

### 1.5 Do the NumPy lab next

Run:

```bash
python labs/02_attention_numpy/self_attention.py
```

As you read the code, identify the line that computes scores, the normalization step, and the weighted value sum. Change the input or seed and observe that the output changes while the shape stays consistent.

### Session 2 checkpoint

Explain why attention output is a weighted mixture, why the weights sum to one, and why residual connections make deep stacks easier to optimize. If you cannot answer with both an equation and an analogy, revisit the section.

---

## Session 3 — Module 2 + Lab 1: generation is a controlled sampling loop

### Learning target

Explain why tokenization affects cost and meaning, how logits become probabilities, and how greedy decoding, temperature, top-k, and top-p alter the next-token choice.

### 2.1 Tokenization: the model reads a code, not raw text

A tokenizer is like a parts catalog that converts a variable-length label into standard item codes. Common words may be one token; rare or compound words may be split into several pieces.

```text
"industrialization"
        ↓
["industrial", "ization"]
        ↓
[token_id_17, token_id_42]
```

The exact split depends on the tokenizer vocabulary and normalization rules. This is why token count is a better cost/length unit than character count.

### 2.2 Lab 1: inspect the local toy tokenizer

Run:

```bash
python labs/01_tokenization/token_inspector.py
```

Then predict the output before running it for:

- `AI systems engineering.`
- `industrialization`
- `KV cache tokens`
- `factory AI engineer`

Notice the important limitation: this lab uses a tiny, greedy, educational vocabulary. It demonstrates the idea, not the behavior of a production BPE or SentencePiece tokenizer.

### 2.3 From logits to the next token

At each step, the model produces one score per vocabulary item. These raw scores are **logits**.

```mermaid
flowchart LR
    A[Context tokens] --> B[Transformer forward pass]
    B --> C[Logits for vocabulary]
    C --> D[Temperature / top-k / top-p]
    D --> E[Choose next token]
    E --> F{Stop token?}
    F -- no --> A
    F -- yes --> G[Decode IDs into text]
```

The loop is autoregressive: the chosen token is appended to the context and the model runs again.

### 2.4 Decoding controls as operating modes

| Setting | What it does | Factory analogy | Typical use |
|---|---|---|---|
| Greedy | Always choose highest-probability token | Fixed rule, repeatable setpoint | Deterministic demos |
| Temperature ↓ | Sharpen the distribution | Favor the most likely operating mode | Extraction, structured output |
| Temperature ↑ | Flatten the distribution | Allow more exploration | Brainstorming |
| Top-k | Keep only k candidates | Permit a fixed number of approved routes | Simple sampling control |
| Top-p | Keep the smallest probability mass covering p | Adaptive approved set | General-purpose sampling |

### 2.5 Hallucination mechanics

The model is optimized to produce plausible continuations, not to guarantee that every statement is grounded in a source. Hallucination risk rises when the prompt asks for facts outside the model’s reliable knowledge, the evidence is missing, or sampling allows many plausible paths. Mitigations are system design: retrieval, tool calls, constrained output, citations, evaluation, and human review.

### Session 3 experiment

Use the toy sampler in `labs/03_sampling/toy_sampler.py` after Lab 1. Run it with at least two temperatures. Record what changes: probability concentration, repeatability, and variety. Do not equate “more random” with “more intelligent.”

---

## Session 4 — Integration: one request, four layers of reasoning

### Scenario

The operator asks: “What is the most likely cause of the pump trip, and what should I check first?”

Walk through the whole chain:

1. **Module 0 — system:** define the boundary, choose tools, track latency and success.
2. **Lab 1 — representation:** convert the request and evidence into token IDs.
3. **Module 1 — mechanism:** attention mixes relevant words and evidence across the sequence.
4. **Module 2 — generation:** logits and decoding produce a response token by token.
5. **Engineering control:** require evidence citations and a safe fallback if the historian fails.

```mermaid
sequenceDiagram
    participant U as Operator
    participant A as App/orchestrator
    participant T as Tokenizer
    participant M as Transformer
    participant H as Historian/tool
    U->>A: Ask about pump trip
    A->>H: Fetch alarms and trends
    H-->>A: Evidence
    A->>T: Encode question + evidence
    T-->>M: Token IDs + positions
    M->>M: Attention + MLP blocks
    M-->>A: Logits, one step at a time
    A->>A: Decode and validate citations
    A-->>U: Evidence-backed answer
```

### Final synthesis challenge

Create a one-page architecture and a one-page experiment report. Your report should include:

- one screenshot or pasted output from Lab 1;
- one attention observation from the NumPy lab;
- one decoding comparison;
- three metrics you would monitor in production;
- one failure mode and containment strategy;
- a sentence explaining why the system is probabilistic even though the orchestration code can be deterministic.

## Assessment rubric

| Level | Evidence |
|---|---|
| Ready to continue | Can draw the stack, explain Q/K/V, trace token → logit → token, and run Lab 1 without help. |
| Needs one more pass | Can repeat definitions but cannot connect them to a concrete request or metric. |
| Go deeper | Can identify whether a bottleneck is compute, memory, queueing, token count, or model quality—and propose a measured experiment. |

## Quick-reference formulas and rules

```text
attention(Q,K,V) = softmax(QKᵀ / √dₖ) V
softmax(zᵢ) = exp(zᵢ) / Σⱼ exp(zⱼ)
```

- Tokens are the model’s working units; token count affects context, latency, and cost.
- Attention mixes information across positions; MLPs transform features at each position.
- Prefill processes the prompt; decode generates one token at a time.
- Greedy decoding is repeatable; sampling trades repeatability for variety.
- A plausible token sequence is not proof of truth; grounding and evaluation are separate system responsibilities.

## Suggested learning materials

Start with one visual explanation, one code walkthrough, and one reference implementation. The links below were checked for availability on 2026-08-25.

1. [3Blue1Brown — Attention in transformers, step-by-step](https://www.3blue1brown.com/lessons/attention/) — best first visual explanation of attention and transformer flow.
2. [Andrej Karpathy — Let’s build GPT: from scratch, in code](https://www.youtube.com/watch?v=kCc8FmEb1nY) — code-first companion for token prediction and a small GPT.
3. [Hugging Face Course](https://huggingface.co/learn/nlp-course/chapter1/1) — structured practice with Transformers, tokenizers, and model usage.
4. [Hugging Face Tokenizers documentation](https://huggingface.co/docs/tokenizers/en/index) — production-oriented tokenizer concepts and APIs.
5. [PyTorch scaled dot-product attention documentation](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html) — concise reference for the optimized attention primitive.
6. [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) — readable visual reference when you want a second explanation of Q/K/V and encoder/decoder structure.

## Instructor / self-study checklist

- [ ] Learner can state the system boundary and the three dashboard metrics.
- [ ] Learner can use the factory-control analogy without confusing it for literal model behavior.
- [ ] Learner can identify Q, K, and V in code or an equation.
- [ ] Learner has run Lab 1 and stated its toy-tokenizer limitation.
- [ ] Learner can explain one difference between greedy, temperature, top-k, and top-p decoding.
- [ ] Learner can name one grounding or evaluation control for hallucination risk.
- [ ] Learner has produced the final architecture and experiment report.
