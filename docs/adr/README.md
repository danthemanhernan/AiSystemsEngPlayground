# Architecture decision records

ADRs capture decisions that affect interfaces, safety, operations, or long-term maintenance. They are short, dated, and immutable in spirit: supersede an old decision with a new ADR rather than rewriting history.

## When to write one

Write an ADR when choosing a serving runtime, data store, retrieval strategy, protocol, trust boundary, deployment topology, or evaluation contract. Do not write one for ordinary refactors.

## Naming

Use `NNNN-short-decision-title.md`, starting at `0001`.

## Required sections

Use [`template.md`](template.md): status, context, decision, alternatives, consequences, validation plan, and review date. Link the ADR from affected lessons and project READMEs.
