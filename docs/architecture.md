# AI Systems Engineering architecture

## Target platform

```text
operator / application
        |
        v
API gateway -> policy + identity -> bounded orchestrator
                                      |        |
                                      |        +--> model router -> inference endpoint(s)
                                      |
                                      +--> retrieval service -> document/event indexes
                                      +--> tool/MCP client -> read-only plant adapters
                                      +--> evaluation + audit events

plant networks -> edge gateway -> local buffer/normalizer -> approved cloud sync
```

The model is one component, not the system boundary. Deterministic code owns authentication, authorization, schemas, timeouts, retries, budgets, audit records, and human approval for consequential actions. The assistant can recommend a next safe check; it does not directly control plant equipment in this curriculum.

## Boundary rules

- Keep corporate IT, plant/OT, and guest traffic in separate trust zones; route only through explicit policy boundaries.
- Treat raw tags, alarms, documents, and model output as different data classes with distinct retention and access rules.
- Prefer read-only adapters and simulated plant data in labs.
- Make every retrieval result and tool result traceable to a stable source ID, timestamp, and request ID.
- Use timeouts, bounded tool calls, circuit breakers, and an explicit “insufficient evidence” state.
- Instrument requests end-to-end with traces, metrics, and structured logs; use shared semantic conventions where they exist.

## Current implementation notes (September 2026)

MCP is taught as a protocol boundary with tools, resources, and prompts, not as permission to let a model bypass application policy. The current MCP specification is the authority for protocol details: <https://modelcontextprotocol.io/specification/2025-11-25/>. OpenTelemetry semantic conventions are the preferred vocabulary for cross-service telemetry: <https://opentelemetry.io/docs/concepts/semantic-conventions/>. Specific model servers, vector stores, and cloud services remain replaceable implementation choices.
