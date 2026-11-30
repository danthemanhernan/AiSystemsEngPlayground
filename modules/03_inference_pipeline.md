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
2. Identify `recompute_history`: it processes the prompt once, then the full growing history after each appended vector.
3. Compare `grow_cache` (repeated `vstack`) with `preallocate_cache` (one allocation, then writes into row slices).
4. Record the median timings; repeat and explain why wall-clock values vary.
5. Run with `--prompt-tokens 100`, then `--prompt-tokens 1600`. Keep `--generated-tokens 80` fixed.
6. Explain why cache memory grows with sequence length even as repeated K/V calculations are avoided.
7. Compare printed final storage with cumulative bytes of old rows copied. These are different quantities.

All three paths use identical vectors and weights and check their final caches
against the same projection reference. This lab processes and caches every appended
vector; it is not a complete generation loop. It omits attention, logits, and
sampling. Its timings do not measure model TTFT or ITL. The corrected baseline
includes prompt processing plus each appended position, so older timing and
work-count examples are not directly comparable.

See the [recorded cache-layout experiment](../lessons/module_3_cache_experiment.md).

## Checkpoint questions

1. Which stage affects TTFT most directly?
2. Why does decode often become memory-bandwidth-sensitive?
3. What is the tradeoff between cache speed and GPU memory?
4. What happens when the cache no longer fits?

## Stretch project

Instrument prompt processing and decode separately, report TTFT and average ITL, and compare cache behavior for short versus long prompts.
