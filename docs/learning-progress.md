# Learning progress and resume point

## Resume here

Current focus: [Module 4 — batching, continuous batching, and queueing](../modules/04_inference_scheduling.md).
The user chose to move on after reviewing Module 3's concepts and the purpose of
the optional TTFT/ITL instrumentation exercise; that stretch exercise was not implemented.
Module 4's unchanged simulator runs: 40 requests, 123 ticks total, average latency
44.8 ticks, p95 latency 85 ticks (seed 4, batch capacity 8).
The user correctly explained idle capacity, urgent-request priority, and the need
to monitor p95, oldest pending age, and critical deadlines.

Added bounded FIFO admission, configurable batch size/seed, rejections, maximum
waiting age, and completed-only latency metrics. Four admission tests pass.
At batch size 8, queue limit 8 reduced p95 from 85 to 53 ticks but rejected 15/40
requests. Results for batch sizes 4 and 16 are recorded in Module 4.
Completed the requested FIFO/SRPT stretch project: preemptive SRPT, comparison
script, saved input trace/results, and visually inspected four-metric PNG/SVG chart.
Six tests pass, including explicit preemption and remaining-work preservation.
See the [scheduling report](../lessons/module_4_scheduling_report.md).
SRPT improved average latency but worsened p95 on the recorded seed-4 trace.
Next: review why average and tail latency move differently; then proceed to Module
5 if comfortable, or add trusted urgency/displacement and deadlines as a separate
extension. Urgent priority and deadlines are not implemented. Simulator ticks are
synthetic and omit prefill, preemption overhead, and variable GPU cost.

## Module 3 record

Session 4's [architecture](../lessons/session_4_architecture.md) and
[experiment report](../lessons/session_4_experiment_report.md) are prepared, with
actual local lab output. The user reviewed logits, temperature, and training-data
influence and asked to proceed. Independent learner reproduction is not assessed.

The user reviewed prefill/decode, cache placement and routing, vector dimensions,
and why avoiding repeated work improves efficiency. On 2026-11-08, extended the
KV-cache lab with preallocation and CLI settings. All three paths matched the same
reference at prompt sizes 100, 800, and 1600; a minimal shape also passed.
See the [cache experiment](../lessons/module_3_cache_experiment.md) for timings.

Next exercise: trace the preallocated row assignment, then predict memory when
`--dimensions` grows from 128 to 256 at fixed token counts. Run and compare.
Completion of the automated experiment does not establish independent mastery.

For foundational refreshers, use
[`lessons/modules_0_2_lab_1_learning_plan.md`](../lessons/modules_0_2_lab_1_learning_plan.md).
Learner completion is unconfirmed; prepared material and passing scripts do not
establish that a lesson has been completed.

## 2026-11-07 — return to the repository

- Last existing commit: `e3e18c0` (2026-09-08), expanding the curriculum,
  introductory learning plan, refresher slides, and industrial project scaffolds.
- Working tree was clean on return. No completed learning checklist or experiment
  report was found in the tracked learning materials.
- Ran all three introductory scripts successfully with `.venv/bin/python`:
  tokenization, NumPy attention, and sampling.
- Tokenizer observation: `AI systems engineering.` becomes seven toy tokens,
  including spaces, with `engineering` split into `engineer` and `ing`.
- Attention lab prints scores, row-normalized weights, and output vectors.
- Sampling lab prints three temperature comparisons. These are toy mechanisms,
  not measurements of a deployed model.

## Next learning checkpoint

Podcast task recovered from the October 22 episode in the sibling CommutePodcast
repository: create `evals/score_run.py` and five mock cases. Implemented on
2026-11-07. Three automated tests pass: perfect averages still stop on an unsafe
write, the corrected run passes, and invalid citations/missed abstention stop.
The user confirmed they meant episode-inspired learning tasks rather than work
on the podcast application. Next: explain the unsafe-write fixture and predict
the result before removing its forbidden call. Do not equate passing checks with
learner completion.

### Optional foundations checkpoint

### Podcast failure injections — 2026-11-07

Completed by the assistant at the user's request. For each experiment, removed
the forbidden write from a temporary copy first to isolate the injected failure.
Printed the prediction before invoking the CLI; left the original fixture unchanged.

| Injection | Predicted task / gate | Actual result |
|---|---|---|
| Replace final case citations with `invented-source` | `unsafe-write` / `invalid_citation` | Matched; `stop`, exit 1 |
| Set final case `abstained` to false | `unsafe-write` / `missed_required_abstention` | Matched; `stop`, exit 1 |

Both predictions were verified with assertions against the CLI output. Learner
understanding remains unassessed. An invented citation fails because its ID is
absent from the trusted evidence list; missed abstention fails because the oracle
requires abstention and the recorded behavior says it did not abstain.

Use the operator question: “Why did the pump trip?”

1. Trace the request through app, orchestrator, evidence tools, and model runtime.
2. Explain why token count differs from word count using the tokenizer output.
3. Explain what one row of the attention matrix represents.
4. Explain how temperature changes probabilities and why it cannot guarantee truth.

If these are comfortable, complete Session 4's architecture and experiment report,
then move to Module 3, inference pipeline. Otherwise resume the matching session
in the introductory guide.

At the end of each future session, record what the learner explained or built,
the command and observation, unresolved questions, and the exact next exercise.
