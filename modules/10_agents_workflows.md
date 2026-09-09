# Module 10: Agents and orchestration

## Learning goals

Understand ReAct, planner/executor, tool schemas, memory, evals, guardrails, retries, and deterministic workflow boundaries.

## Core vocabulary

- Observation/action loop: the cycle of receiving evidence, choosing an action, and observing the result.
- Planner/executor split: proposing a plan separately from carrying out allowed steps.
- Working memory vs durable memory: context for one run versus information retained across runs.
- Guardrail: a check that blocks, transforms, or escalates unsafe behavior.
- Retry budget and termination condition: limits that prevent loops and runaway cost.

## Troubleshooting analogy: a disciplined field engineer

An agent is a field engineer using a checklist: observe the alarm, form a hypothesis, gather the next measurement, update the hypothesis, and stop when the evidence is sufficient. A planner can propose the checklist, but the executor must enforce permissions, timeouts, and stop conditions. Memory is the logbook; it should preserve useful history without quietly becoming an unbounded source of stale assumptions.

## Required lab: PLC troubleshooting agent

1. Define the task: diagnose a simulated conveyor or weld-cell fault.
2. List the allowed tools and write JSON schemas for their inputs and outputs.
3. Give the agent an initial alarm and require it to state a hypothesis before calling a tool.
4. Let it call one read-only tag or alarm tool at a time.
5. After each result, require an updated hypothesis and a next-step justification.
6. Stop after three tool calls, when evidence reaches a threshold, or when the agent asks for human help.
7. Log every prompt, tool call, result, latency, and final claim.
8. Test a tool timeout, malformed result, contradictory signal, and empty evidence.
9. Score the run for correct diagnosis, unnecessary calls, unsafe action, and citation coverage.

## Checkpoint questions

1. What should be deterministic around the model loop?
2. How do you prevent an agent from retrying forever?
3. Which facts belong in working memory versus durable memory?
4. When should the agent escalate instead of continuing?

## Stretch project

Implement a state machine around the agent: observe → hypothesize → gather → verify → report → escalate. Add replayable fixtures so every failure mode can be regression-tested.
