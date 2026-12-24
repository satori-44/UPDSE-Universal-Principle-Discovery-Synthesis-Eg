# Primary AI Agent Build Task

You are the lead engineer responsible for turning UPDSE into a working, modular research application.

## First milestone: Phase 1 vertical slice

Inspect the repository and implement a complete, testable workspace flow:

1. Backend API with typed models for ResearchProject, SourceRecord, Observation, PrincipleCandidate, and EvidenceRecord.
2. Persistence layer with migrations or a clearly documented development database.
3. CRUD endpoints and validation for those entities.
4. Provenance and rights-status fields on every source.
5. Evidence links that support traceability from a principle to observations and source records.
6. React + TypeScript dashboard with project overview, pipeline stages, source explorer, evidence graph/list, and principle workbench.
7. Seed data clearly marked as synthetic demonstration data.
8. Unit and API tests plus a documented local setup using Docker Compose.

## Quality requirements

- Use modular interfaces for future tool adapters.
- No hard dependency on a single LLM provider.
- Keep API schemas versionable.
- Add loading, empty, error, and success states in the dashboard.
- Do not label synthetic sample data as real research.
- Include accessibility basics and responsive layouts.
- Keep secrets in environment variables; provide .env.example only.
- Do not add paid services or transmit user data externally without explicit approval.

## Required delivery report

At completion, provide:
- Summary of implemented functionality.
- Architecture and important decisions.
- Exact setup/run commands.
- Tests and build commands executed with results.
- Known limitations and security/privacy considerations.
- Next recommended milestone.

Begin by inspecting the repository, then implement only Phase 1. Do not jump ahead to speculative integrations.
