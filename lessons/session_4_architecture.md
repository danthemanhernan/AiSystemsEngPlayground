# Session 4 — Factory assistant architecture

Prepared 2026-11-07. Design exercise; this is a proposed system, not a deployed assistant.

## Request and system boundary

Operator: “Why did the pump trip?” The assistant gathers evidence, ranks supported
causes, and recommends safe checks. It does not reset equipment or write PLC tags.
The application team operates the app, orchestrator, read-only tool adapters,
validation, and observability. A hosted model runtime, if selected, is an external
dependency. The PLC's existing control and protection logic remains authoritative.

```mermaid
flowchart LR
    U[Operator] --> A[App: identity and question]
    A --> O[Orchestrator]
    O --> T[Read-only tools: alarms, historian, manuals]
    T --> E[Timestamped evidence with source IDs]
    E --> O
    O --> R[Model runtime: tokenize and prefill]
    R --> D[Decode response tokens]
    D --> V[Validate citations and policy]
    V --> A
    V --> L[Metrics and evaluation trace]
```

## One request through the system

1. The app accepts the question and identity. The orchestrator resolves the pump
   and time window, requesting clarification if they are ambiguous.
2. Read-only tools retrieve alarms, current/historical measurements, and relevant
   manual excerpts. Results carry source IDs and timestamps.
3. The orchestrator builds a prompt containing the question, evidence, and rules
   to cite sources and acknowledge uncertainty.
4. The runtime tokenizes that prompt. Prefill processes the prompt and initializes
   attention state. Decode produces subsequent tokens using the retained state.
5. Validation checks the answer's cited IDs and policy compliance before display.
   Verifying that cited content actually supports a diagnosis requires additional
   checks; ID validity alone is insufficient.
6. The operator receives ranked hypotheses, evidence, uncertainty, and safe checks.
   No cause is asserted here because this exercise contains no actual pump data.

## Acceptance and failure behavior

Monitor p95 end-to-end latency, cost per request, and grounded-answer success rate
on a versioned task set. Separately trace tool latency, runtime TTFT, and inter-token
latency to locate delays. Collect a baseline before choosing numeric targets.

If historian evidence is missing or stale, do not invent a cause. State the limit,
offer available evidence, and escalate or request a safe verification. Enforce
read-only permissions in the tool adapter before any call executes. The offline
evaluator detects trace violations afterward; it is not an execution interlock.

## Design review

A fixed read-only workflow is easier to test than an unrestricted tool loop for
this first slice. The tradeoff is less flexibility for unusual investigations.
Deterministic code controls permissions, retries, and validation, while model
generation remains probabilistic. This separation contains uncertainty without
pretending it has been eliminated. Follow
[ADR 0001](../docs/adr/0001-read-only-industrial-boundary.md) for the action boundary.
