# UPDSE — Universal Principle Discovery & Synthesis Engine

UPDSE is a modular research system for discovering, testing, and synthesizing generalizable principles from evidence across domains: software, science, storytelling, film, music, design, philosophy, and human creativity.

**The goal is not to copy works.** UPDSE stores source references, metadata, observations, evidence, and derived principles. It builds original explanatory models and tests whether those models generalize.

## Current status

This repository is the initial project foundation and agent build specification. It is not yet a finished discovery engine. Real ingestion, model integrations, evaluation pipelines, and production deployment remain to be implemented.

## Architecture

The research lifecycle is organized into ten stages:

1. **Scope & question formation** — define the domain, target phenomenon, constraints, and success criteria.
2. **Source discovery** — identify high-quality, diverse, legally accessible evidence.
3. **Acquisition & normalization** — ingest permitted text, audio, video, images, code, and structured data.
4. **Feature and structure extraction** — identify relevant components, events, patterns, and measurable attributes.
5. **Cross-example comparison** — compare creators, artifacts, contexts, outcomes, and counterexamples.
6. **Principle induction** — propose candidate mechanisms and generalizable principles.
7. **Causal and theoretical modeling** — distinguish correlation from causal explanation and formalize hypotheses.
8. **Validation & falsification** — test on held-out examples, counterexamples, replications, and prospective tasks.
9. **Synthesis & invention** — combine validated principles into original methods, workflows, and systems.
10. **Human review & continuous learning** — visualize evidence, uncertainty, limitations, and user feedback.

## Design principles

- Evidence before confidence; hypotheses are never presented as established laws.
- Track provenance, licensing, uncertainty, and counterevidence.
- Prefer causal explanations and prospective validation over pattern matching alone.
- Preserve human agency, consent, dignity, and wellbeing when research concerns people.
- Do not optimize human-facing systems for attention or persuasion at the expense of user welfare.
- Use lawful access and retain references and derived findings rather than unauthorized copies of protected works.

## Planned stack

- Backend: Python 3.11+, FastAPI, Pydantic
- Dashboard: React, TypeScript, Vite
- Storage: PostgreSQL for structured records; object storage for authorized datasets
- Research: pluggable adapters for search, media processing, embeddings, statistics, causal inference, and model providers
- Operations: Docker Compose, automated tests, CI

## Quick start

See [BUILD_PLAN.md](BUILD_PLAN.md), [ARCHITECTURE.md](ARCHITECTURE.md), and [AGENT_TASK.md](AGENT_TASK.md) for the staged implementation plan. The initial build should prioritize a working vertical slice: create a research project, register sources, record observations, propose principles, attach evidence, and visualize the chain from source to validated finding.

## Development

Contributions should include tests, provenance handling, and explicit status labels for implemented, experimental, and planned features. Never claim a model or tool integration works until it has been executed and verified.
