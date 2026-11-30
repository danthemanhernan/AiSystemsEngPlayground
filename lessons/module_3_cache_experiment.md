# Module 3 — cache organization experiment

Executed 2026-11-08. Offline NumPy mechanism experiment; CPU, float64, 128-dimensional
K and V vectors, 80 appended positions. No model, network, GPU, or paid API.

## Question and mechanism

Does avoiding repeated copying improve the cached path without changing its results?

`grow_cache` uses `vstack`, which allocates a larger array and copies prior rows on
every append. `preallocate_cache` reserves `prompt + appended` rows once, then fills
each next row. Both retain the same final vectors. This fixed-capacity design needs
a capacity estimate and can waste reserved space if generation ends early.

## Method

Inputs and projection weights use a fixed random seed and are prepared outside timing.
All paths process the same prompt and appended vectors. Each path warms up and is
checked against direct projection of the entire input, with tolerance for floating-point
rounding. Five timed trials rotate execution order; reported times are medians.
Allocation, K/V projection, and append operations are included in the timed functions.

```bash
.venv/bin/python labs/05_kv_cache/toy_kv_cache.py --prompt-tokens 100
.venv/bin/python labs/05_kv_cache/toy_kv_cache.py --prompt-tokens 800
.venv/bin/python labs/05_kv_cache/toy_kv_cache.py --prompt-tokens 1600
```

## Observed results

| Prompt positions | Recompute history, ms | Growing cache, ms | Preallocated cache, ms | Growing / preallocated |
|---|---|---|---|---|
| 100 | 2.268 | 0.985 | 0.431 | 2.29× |
| 800 | 13.501 | 3.010 | 0.657 | 4.58× |
| 1600 | 28.289 | 14.718 | 0.930 | 15.83× |

These are individual local benchmark runs, not universal speedup guarantees.
Thread scheduling, memory allocation, and numerical-library behavior affect timings.

For the 800-position prompt, both cached paths finish with two `880 × 128`
arrays: **1,802,240 bytes** combined. The growing path copies **137,543,680 bytes
of old rows cumulatively** while extending those arrays. This is copying volume,
not peak memory consumption. Preallocation copies zero old rows during appends;
it still writes the initial prompt and each new row.

## Verification and limits

Every path passed the numerical comparison for prompt sizes 100, 800, and 1600.
A minimal configuration (one prompt position, one appended position, one dimension)
also passed. The lab now uses identical inputs instead of drawing unrelated random
vectors for each path. Its baseline also processes the final appended position,
making all three paths cover the same sequence.

The code does not compute attention or a next-token distribution. In real causal
generation, sampling the last output token does not require another forward pass
to cache that final token. Our `generated_tokens` option means appended vectors
that are actually processed, so final cache rows are explicitly `P + G` here.
These results establish array/projection equivalence, not model-output equivalence.

## Next learning step

Trace `k[row:row + 1] = x[row:row + 1] @ wk`: the right-hand side computes one new
key vector; the left-hand side chooses its reserved row. Then vary `--dimensions`
from 128 to 256 and predict final storage before running. With the same row count
and dtype, K+V storage doubles; projection arithmetic also grows because the
square projection weights become larger. No particular timing ratio is guaranteed.
