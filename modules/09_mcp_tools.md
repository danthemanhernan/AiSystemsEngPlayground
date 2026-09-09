# Module 9: MCP and tool use

## Learning goals

Understand MCP servers, tools/resources/prompts, client/server boundaries, and how agents safely call external systems.

## Core vocabulary

- Tool: an operation that performs an action or query.
- Resource: data exposed for reading without pretending it is an action.
- Schema: structured input/output contract for a tool.
- Capability boundary: the permissions and side effects a client grants.
- Idempotency and auditability: safe repetition and traceable invocation history.

## API-contract analogy: a typed service boundary

An MCP server is like a plant API gateway with typed endpoints. The client can discover what is available, submit validated arguments, and receive structured results. The boundary should make dangerous actions explicit, limit permissions, and leave an audit trail. The model may suggest a call; the client and server enforce whether that call is allowed.

## Required lab: MCP-like local server

1. Install the listed dependencies, then run uv run uvicorn labs.mcp_like_server.server:app --reload.
2. Open /docs and inspect the four endpoints.
3. Call GET /tools/list and record the advertised capabilities.
4. Call POST /tools/read_tag with {"tag":"WELD_01.CURRENT"}.
5. Call GET /tools/recent_alarms and connect the timestamps to the tag reading.
6. Call GET /tools/historian_window?tag=WELD_01.CURRENT&minutes=10.
7. Call GET /tools/lookup_manual?asset=WELD_01; treat the excerpt as a source, not as model memory.
8. Add an unknown tag test and define the expected null/error behavior.
9. Add a read-only/read-write distinction before exposing any action that changes plant state.

## Checkpoint questions

1. Which operations are safe to retry?
2. What must a tool schema make explicit?
3. Why should raw credentials never be placed in a model prompt?
4. How would you audit a tool call after the fact?

## Stretch project

Add a request ID, caller identity, latency field, and structured error envelope to every endpoint. Then write an allowlist that blocks any future write-capable tool by default.
