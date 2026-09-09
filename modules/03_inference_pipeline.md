# Module 3: Prefill, decode, and KV cache

## Learning goals

Understand the two-stage inference path, why prefill is compute-heavy, why decode is memory-bandwidth-heavy, and how KV cache prevents recomputation.

## Core vocabulary

- **Prefill:** processing all prompt tokens to initialize model state.
- **Decode:** generating output one token at a time.
- **KV cache:** stored attention keys and values for tokens already processed.
- **Time to first token (TTFT):** delay before streaming begins.
- **Inter-token latency (ITL):** time between generated tokens.

## Dataflow analogy: compile once, execute many times

Prefill is like compiling a batch recipe: read the full input and prepare intermediate state. Decode is like executing the next operation repeatedly while retaining the compiled state. Recomputing the entire history for every output token is like recompiling the recipe before every machine cycle.

## Required lab: toy KV cache

1. Run `uv run python labs/05_kv_cache/toy_kv_cache.py`.
2. Identify the `recompute` loop: it processes `prompt_tokens + t` on every step.
3. Identify the cached path: it computes the prompt once, then calls `compute_kv(1)` for each new token.
4. Record the printed speedup; repeat once and explain why wall-clock values vary.
5. Reduce `prompt_tokens` to `100` and compare the speedup; then raise it to `1600`.
6. Explain why cache memory grows with sequence length even as compute per new token falls.
7. Add a printed estimate of cache rows: `prompt_tokens + generated_tokens`.

## Checkpoint questions

1. Which stage affects TTFT most directly?
2. Why does decode often become memory-bandwidth-sensitive?
3. What is the tradeoff between cache speed and GPU memory?
4. What happens when the cache no longer fits?

## Stretch project

Instrument prompt processing and decode separately, report TTFT and average ITL, and compare cache behavior for short versus long prompts.
