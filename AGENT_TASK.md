# Primary AI Agent Build Task

You are the lead engineer responsible for continuing UPDSE as a modular research application.

## Current baseline

Phase 1 provides a FastAPI + SQLite API and React/TypeScript dashboard for research projects, source references, observations, candidate principles and evidence links. First audit the repository and run tests.

## Current Phase 2 baseline\n\nThe adapter registry exposes a local metadata-only adapter. Browser-side SHA-256 metadata registration creates a source record and completed ingestion-job record; duplicate checksums are rejected. File bytes are not uploaded or analyzed. Remote search and LLM adapters remain disabled.\n\n## Next milestone: local processing foundation

1. Define a typed SourceAdapter contract: capabilities, modality, rights/access requirements, privacy profile, configuration schema, health check and contract tests.
2. Implement local-file metadata/import first. Store file metadata, checksums, provenance and authorized derived data; do not archive protected works.
3. Add ingestion jobs with queued/running/completed/failed states, progress, timestamps, logs and safe retries.
4. Add API endpoints to register adapters, inspect health, create jobs and inspect job status.
5. Add dashboard Tool Registry and Ingestion Monitor with available/configuration-required/blocked states.
6. Test rights metadata, duplicate detection, failed imports, job transitions and provenance retention.
7. Keep remote search, LLM providers, transcription APIs and paid tools disabled until explicitly configured and approved.

## Quality requirements

- Read AGENTS.md, ARCHITECTURE.md, BUILD_PLAN.md and docs/BUILD_STATUS.md first.
- Preserve provenance, rights status, counterevidence and uncertainty.
- Separate observation, interpretation, hypothesis and validated result.
- For human-related research protect privacy, consent, dignity, agency and wellbeing; do not optimize manipulation.
- Never fabricate tool status, sources, benchmarks or validation outcomes.
- Run backend tests, frontend build and relevant integration tests.
- Update docs/BUILD_STATUS.md with verified status.

## Delivery report

Report implemented functionality, changed files, exact commands and results, limitations, security/privacy implications and next milestone. Do not claim the entire discovery engine is complete.
