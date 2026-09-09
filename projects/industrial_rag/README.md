# Industrial RAG

## Purpose

Build an evidence-grounded retrieval system for maintenance manuals, work orders, alarm histories, and historian-style events. The system must be useful when evidence is incomplete and must say so instead of inventing a diagnosis.

## Scope

In scope: ingestion, stable IDs, metadata, chunking, embeddings, hybrid retrieval, reranking, citations, evaluation, and observability. Out of scope: direct control of equipment and unsupervised maintenance actions.

## Incremental milestones

1. Ingest a small versioned corpus with `asset_id`, `source_id`, timestamp, document type, and provenance.
2. Compare fixed-size, section-aware, and event-window chunking.
3. Implement lexical and vector retrieval, then measure recall@k and citation validity.
4. Add metadata filtering and reranking; keep the top evidence traceable.
5. Add an answer contract: evidence, conclusion, uncertainty, safe next check, and citations.
6. Create a golden set with answerable, unanswerable, stale, and conflicting cases.
7. Integrate with the capstone and Industrial Edge Framework.

## Acceptance criteria

- Every claim in a diagnosis links to a source ID.
- Unanswerable questions return an explicit insufficient-evidence result.
- Ingestion is repeatable and supports corpus/embedding versioning.
- Evaluation records recall@k, citation validity, groundedness, latency, and cost.
