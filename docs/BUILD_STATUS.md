# Build Status

## Phase 0 — Foundation
- [x] Ten-stage research lifecycle and architecture documented.
- [x] Principle schema, tool registry and AI-agent instructions.
- [x] GitHub Actions CI workflow.

## Phase 1 — Research workspace vertical slice
- [x] Project create/list/read API.
- [x] SQLite persistence for projects, sources, observations, principles and evidence.
- [x] Source rights/access metadata and provenance.
- [x] Source-linked observations.
- [x] Candidate principles with mechanism, scope, confidence and falsification plan.
- [x] Evidence relationships: supports, contradicts, contextualizes.
- [x] Cross-project source/evidence checks.
- [x] Dashboard forms and record lists.
- [x] Backend tests: 4 passed locally.
- [ ] Frontend production build: not verified; npm install did not complete in the development environment.
- [ ] Docker end-to-end run: not verified.

## Not implemented
Agent orchestration, automated web/media ingestion, multimodal feature extraction, causal modeling, experiment execution, synthesis benchmarking, authentication and production hardening.

## Next milestone
Phase 2: local-file metadata ingestion, typed source adapter contracts, background job tracking and adapter health dashboard. Keep remote services disabled by default.


## Phase 2 — Ingestion foundation (initial metadata-only slice)
- [x] Adapter registry endpoint exposes local metadata adapter and explicitly disabled remote providers.
- [x] Browser-side SHA-256 metadata registration and duplicate detection.
- [x] Ingestion job records with status, progress, source link, checksum and privacy message.
- [x] File bytes stay in browser; this slice registers metadata only and does not process file contents.
- [x] Backend tests: 6 passed locally.
- [ ] Frontend production build and Docker end-to-end validation remain pending.
- [ ] Local document/audio/video processing is not implemented.
