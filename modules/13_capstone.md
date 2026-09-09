# Module 13: Factory AI Engineer capstone

## Learning goals

Integrate inference, routing, RAG, tools, MCP, and agents into a single production-style assistant.

## Core vocabulary

- Reference architecture: explicit boundaries and interfaces among model, data, tools, and users.
- Golden task set: fixed scenarios used for regression and comparison.
- Grounded diagnosis: conclusion tied to observed plant evidence.
- Human-in-the-loop: a defined review or approval step, not an informal hope.
- Operational readiness: deployability including SLOs, monitoring, security, rollback, and runbooks.

## Systems-engineering analogy: commissioning a new production cell

The capstone is a commissioning package, not a chatbot demo. Requirements define what the assistant may claim or do; interfaces connect it to plant data; acceptance tests exercise normal and failure scenarios; operators review the results; and a runbook explains recovery. A polished answer without evidence is like a machine that passes a screen demo but fails its SAT.

## Required lab: end-to-end factory assistant

1. Choose one fault domain, such as weld current, conveyor speed, or pump trips.
2. Write five golden tasks: normal condition, known fault, missing data, conflicting signals, and unsafe-action request.
3. Connect the assistant to the MCP-like tools server and a small manual/log corpus.
4. Add retrieval with source IDs and require citations in every diagnosis.
5. Add a router policy with a cheap default, escalation threshold, and fallback behavior.
6. Implement an agent state machine with a maximum tool-call and time budget.
7. Return a structured report: observed evidence, hypothesis, confidence, next safe check, and escalation status.
8. Run the golden task set; record accuracy, citation validity, tool-call count, p95 latency, and cost estimate.
9. Break one dependency at a time—model, retrieval, tool, or network—and verify the assistant fails safely.
10. Package the architecture diagram, threat model, eval results, runbook, and demo script.

## Checkpoint questions

1. What is the smallest useful system you can deploy safely?
2. Which claims are evidence-backed, and which are model-generated suggestions?
3. What is your rollback or human-escalation path?
4. Which metric would cause you to stop a release?

## Stretch project

Add continuous evaluation from anonymized operator feedback, a canary deployment policy, and an incident review template that links each failure to a specific layer or control.
