# Tool Registry Plan

Adapters should declare: name, version, capabilities, input/output schema, modality, local/remote execution, license, cost profile, privacy profile, rate limits, health check, and test coverage.

## Planned capability groups

- Discovery: web search, scholarly indexes, catalogs, metadata APIs.
- Documents: PDF parsing, OCR, structure extraction, citation parsing.
- Audio: transcription, diarization where lawful, acoustic and music feature extraction.
- Video: scene detection, shot segmentation, frame sampling, speech and subtitle extraction.
- Code: repository indexing, AST analysis, tests, dependency and license inspection.
- Analysis: embeddings, clustering, graph analysis, statistics, causal inference, simulation.
- Synthesis: structured report generation, method composition, experiment design.
- Evaluation: benchmark execution, human review, quality and safety evaluation.

No adapter should be marked available until installed/configured and its health check and contract tests pass.
