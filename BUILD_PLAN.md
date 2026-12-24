# UPDSE Build Plan

## Phase 0 — Foundation
- [x] Project scope, architecture, ten-stage lifecycle and agent instructions.
- [x] Principle schema, tool registry plan and CI workflow.

## Phase 1 — Research workspace vertical slice
- [x] FastAPI project create/list/read endpoints.
- [x] SQLite persistence for projects, sources, observations, principles and evidence.
- [x] Source provenance and rights/access metadata.
- [x] Source-linked observations.
- [x] Candidate principles with mechanism, scope, confidence and falsification plan.
- [x] Evidence links: supports, contradicts or contextualizes.
- [x] Project-level integrity checks.
- [x] Dashboard forms and record views.
- [x] Backend lint and six API tests verified in GitHub Actions CI run #49.
- [x] Frontend production build verified in GitHub Actions CI run #49.
- [ ] Docker end-to-end validation.

## Phase 2 — Ingestion foundation
- [x] Initial local-file metadata-only intake: filename, MIME type, byte size and browser-computed SHA-256 registration.
- [x] Duplicate checksum detection within a project.
- [x] Source reference and completed metadata-job record.
- [ ] Typed adapter contracts and capability registry.
- [ ] Local content-processing worker with explicit storage permissions, supported formats, size limits and retention controls.
- [ ] Ingestion job lifecycle with progress, logs, retries and provenance for actual processing.
- [ ] Dashboard adapter health and ingestion monitor.
- No external or paid integration without explicit approval.

## Phase 3 — Comparative analysis
- Feature extraction, cross-source comparison, clustering and graph relationships.
- Counterexample retrieval and human annotation.

## Phase 4 — Hypothesis and model workbench
- Formalize candidate principles, predictions and falsification criteria.
- Statistical, causal and simulation tools.
- Competing explanations and uncertainty.

## Phase 5 — Validation
- Held-out evaluation, replication, benchmark datasets and prospective experiments.
- Calibrated confidence and scope conditions.

## Phase 6 — Synthesis and evaluation
- Generate original methods from supported principles.
- Compare against baselines with predeclared metrics and human-welfare constraints.

## Phase 7 — Production hardening
- Authentication, permissions, audit logs, privacy controls, deployment, monitoring and backups.

A phase is complete only when its features run, tests pass, docs are updated and limitations are stated.

## Phase 2 checkpoint — metadata intake
An initial local metadata-only adapter is implemented. It registers filename, MIME type, byte size and browser-computed SHA-256, stores a source reference and completed metadata job, and rejects duplicate checksums within a project. File bytes are not uploaded or analyzed. The next step is a local processing worker, but only after defining storage permissions, supported formats, size limits and retention controls.
