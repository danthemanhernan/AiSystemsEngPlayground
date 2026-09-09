# Module 8: RAG and context engineering

## Learning goals

Understand embeddings, chunking, retrieval, reranking, context windows, citation grounding, and failure modes.

## Core vocabulary

- Embedding space: vector space where semantically related items can be close.
- Chunk: retrievable unit of a document or event stream.
- Recall and precision: how much relevant evidence is found and how much retrieved evidence is relevant.
- Reranker: a second-stage scorer that orders candidate passages more carefully.
- Grounding: tying an answer to retrieved evidence with traceable citations.

## Information-retrieval analogy: the maintenance library desk

The embedding index is a card catalog organized by meaning rather than alphabet. Chunking decides how much context fits on each card. Retrieval finds plausible cards; reranking puts the most useful cards on top; the answer writer must cite the cards it actually used. A perfect writer cannot compensate for a catalog that never retrieved the right maintenance bulletin.

## Required lab: factory manual/log retrieval assistant

1. Collect five short manual excerpts and five synthetic log entries with stable IDs.
2. Split each source into chunks and attach metadata: asset, timestamp, document type, and source ID.
3. Create an embedding for each chunk with a local model or a deterministic toy vector.
4. Embed the query: “Why is weld current high, and what should I inspect first?”
5. Retrieve the top five chunks by cosine similarity.
6. Rerank them using asset match, recency, and keyword overlap.
7. Assemble a prompt containing only the top evidence and require [source_id] citations.
8. Test an unanswerable question; the assistant should say evidence is insufficient.
9. Measure recall@k, citation validity, and answer groundedness.

## Checkpoint questions

1. How can chunk size hurt both retrieval and generation?
2. What is the difference between recall@k and citation validity?
3. Why should metadata filters happen before or alongside semantic search?
4. What does a safe “not enough evidence” response look like?

## Stretch project

Compare fixed-size, section-aware, and event-window chunking on the same question set. Build a small error table for missed evidence, irrelevant evidence, and unsupported claims.
