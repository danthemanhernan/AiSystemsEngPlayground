# Research and maintenance policy

## Source priority

1. Official specifications, documentation, and security guidance.
2. Original research papers and technical reports.
3. Maintainer engineering posts and conference talks.
4. Engineering write-ups from teams operating the system at scale.
5. Community tutorials, only after validating their claims against primary sources.

## Claim discipline

Separate every lesson into stable concepts and current practice. Claims about versions, defaults, benchmarks, pricing, model quality, adoption, or safety must carry a review date and a source. If evidence is unavailable, label the statement as an experiment, hypothesis, or project assumption.

## Updating a lesson

When a fast-moving dependency changes, update the metadata, add a `What's changed?` entry, preserve the stable explanation, and record a decision in `docs/adr/` if the change affects architecture. Prefer reproducible local tests over unverified claims.

## Current baseline references

- [Model Context Protocol specification](https://modelcontextprotocol.io/specification/2025-11-25/)
- [OpenTelemetry semantic conventions](https://opentelemetry.io/docs/concepts/semantic-conventions/)
- [NIST Generative AI Profile](https://www.nist.gov/itl/ai-risk-management-framework)
- [vLLM documentation](https://docs.vllm.ai/)

These are starting points, not endorsements. A project must validate the selected implementation against its own latency, data, security, and operating constraints.
