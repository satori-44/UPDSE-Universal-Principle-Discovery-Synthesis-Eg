# Build Plan

## Phase 0 — Foundation
- Repository conventions, typed schemas, configuration, logging, CI, and tests.
- Document architecture, rights/provenance model, and agent workflow.

## Phase 1 — Research workspace vertical slice
- Create/list research projects.
- Register source records with provenance and rights status.
- Create observations linked to sources.
- Create principle candidates linked to observations.
- Record supporting and contradicting evidence.
- Dashboard visualizes projects, pipeline status, and source-to-principle traceability.

## Phase 2 — Ingestion adapters
- Add connectors for public web metadata, user-provided files, books/documents where authorized, audio, and video.
- Add queueing, retries, deduplication, and extraction logs.
- Store derived features separately from source assets.

## Phase 3 — Comparative analysis
- Cross-source feature extraction and comparison.
- Pattern discovery, clustering, graph relationships, and counterexample retrieval.
- Human review and annotation.

## Phase 4 — Hypothesis and model workbench
- Formalize candidate principles and predictions.
- Add statistical, causal, and simulation tools.
- Track competing explanations and falsification criteria.

## Phase 5 — Validation
- Held-out evaluation, replication, benchmark datasets, and prospective experiments.
- Calibrated confidence and scope conditions.
- Reproducible experiment records.

## Phase 6 — Synthesis and evaluation
- Generate original methods from validated principles.
- Compare against human-designed baselines with predeclared metrics.
- Include safety, quality, and human-welfare constraints.

## Phase 7 — Production hardening
- Authentication, permissions, audit logs, privacy controls, deployment, monitoring, backups, and documentation.

## Definition of done
A phase is complete only when its features run, tests pass, documentation is updated, and limitations are stated. A design document or mock dashboard is not an implemented capability.
