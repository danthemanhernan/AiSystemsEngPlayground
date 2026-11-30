# Session 4 — Experiment report

Executed by the assistant on 2026-11-07 using the existing local `.venv`.
These results document toy mechanisms, not learner assessment or deployed-model performance.

## Reproduce

```bash
.venv/bin/python labs/01_tokenization/token_inspector.py
.venv/bin/python labs/02_attention_numpy/self_attention.py
.venv/bin/python labs/03_sampling/toy_sampler.py
```

## Tokenization observation

Actual output:

```text
TEXT: AI systems engineering.
TOKENS (7): ['AI', ' ', 'systems', ' ', 'engineer', 'ing', '.']
```

Three words produce seven tokens: spaces and punctuation count, and `engineering`
splits. The toy vocabulary uses longest-match splitting and character fallback;
it is not a production tokenizer. More tokens mean more position vectors, not
larger embedding dimensions.

## Attention observation

The input has four positions with three features each. The score and weight
matrices are 4 × 4, and the output is 4 × 3. The last weight row printed:

```text
                 motor  current  alarm  tripped
tripped          0.236  0.243    0.266  0.255
```

It describes the mixture of value vectors used to update the last position.
The rounded row sums to 1.000. `alarm` receives the largest weight in that row,
but the projections are random, not trained: this is not learned pump expertise.
This lab has no causal mask. A causal decoder must mask future positions; do not
infer that earlier tokens can access future tokens during text generation.

## Decoding comparison

The sampler holds logits and top-k=3 fixed while changing temperature:

| Temperature | P(alarm) | P(fault) | P(current) | Sampled token in this run |
|---|---|---|---|---|
| 0.2 | 0.665 | 0.245 | 0.090 | alarm |
| 0.7 | 0.432 | 0.324 | 0.244 | current |
| 1.2 | 0.390 | 0.330 | 0.280 | current |

The probability distribution becomes flatter as temperature increases. All other
candidates are excluded by top-k. The chosen token is random and can differ on
rerun; one draw does not establish empirical sampling frequencies. Logits are
hand-written in this lab; in a trained model they are computed from learned weights
and the current context. Low temperature adds no evidence and cannot establish truth.

## System synthesis

Use the [architecture note](session_4_architecture.md) for the pump request.
Monitor p95 latency, cost/request, and grounded-answer success rate. A missing
historian response requires explicit uncertainty and a safe fallback. Model output
can vary even while surrounding policy checks follow deterministic rules.

## Module 3 handoff

The model does not start the entire computation from scratch for every output
token. Prefill processes the prompt; decode extends it token by token. A KV cache
retains past keys and values. New queries still attend over prior keys and values.
Next, use [Module 3](../modules/03_inference_pipeline.md) to measure the toy cache
tradeoff. Its NumPy timings are illustrative and not a GPU serving benchmark.
