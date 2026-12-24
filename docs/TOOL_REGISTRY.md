# Tool Registry and Adapter Contract

Adapters are replaceable capability providers. The core research workflow must not depend on one vendor.

## Required metadata
- Stable ID, name, version and maintainer.
- Capabilities, supported modalities and input/output schemas.
- Local/remote execution, network destinations and size limits.
- License, terms, source-rights constraints and privacy profile.
- Data retention, cost, rate limits and required credentials.
- Health-check method, status and last verification timestamp.
- Contract tests and failure modes.

## Planned capability groups
- Discovery: public web search, scholarly catalogs and bibliographic metadata.
- Documents: PDF parsing, OCR, structure and citation extraction.
- Audio: transcription and acoustic/music feature extraction where lawful.
- Video: scene/shot segmentation, frame sampling and subtitle extraction.
- Code: repository indexing, AST analysis, tests and license inspection.
- Analysis: embeddings, clustering, graph analysis, statistics, causal inference and simulation.
- Synthesis: structured reports, method composition and experiment design.
- Evaluation: benchmark execution, human review, quality and safety evaluation.

Lifecycle: unregistered → configured → health_checked → available. Failure states include configuration_required, blocked and unhealthy. Never mark an adapter available until health checks and contract tests pass.

Phase 2 starts with local-file metadata import and ingestion jobs. Do not upload user files or invoke paid/remote services without explicit approval.
