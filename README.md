# UPDSE — Universal Principle Discovery & Synthesis Engine

UPDSE is a modular research system for discovering, testing, and synthesizing generalizable principles from evidence across software, science, storytelling, film, music, design, philosophy and human creativity.

**The goal is not to copy works.** UPDSE stores source references, metadata, observations, evidence and derived principles. It builds original explanatory models and tests whether they generalize.

## Current status

**Phase 1 vertical slice and the initial Phase 2 metadata-intake slice are published:** FastAPI + SQLite backend and React dashboard workflows for projects, source references, observations, candidate principles and supporting/contradicting/contextual evidence. Four backend tests passed in the development environment. Frontend production build remains unverified because npm dependencies could not be installed in that environment. External AI agents, content processing, media analysis, experiments, causal discovery and synthesis benchmarking are not implemented. The Phase 2 adapter currently records file metadata only; it does not upload or analyze file contents.

## Ten-stage research lifecycle

1. Objective intelligence — define phenomenon, question, variables, constraints and success criteria.
2. Discovery intelligence — find diverse, high-quality, legally accessible evidence and counterexamples.
3. Multimodal deconstruction — inspect authorized text, audio, video, images, code and structured data.
4. Fundamental investigation — explore mechanisms across disciplines.
5. Pattern and relationship — compare examples without confusing correlation with causation.
6. Principle discovery — propose scoped, falsifiable candidate principles.
7. Experimental intelligence — design tests, challenge assumptions and preserve null results.
8. Synthesis and invention — combine supported principles into original methods.
9. Performance intelligence — compare methods against baselines on held-out evaluations.
10. Meta-intelligence — improve research strategies using measured performance.

## Phase 1 capabilities

- Create, list and read research projects.
- Register source references with rights/access basis and rights status.
- Record observations linked to sources.
- Propose principles with mechanisms, scope, confidence and falsification plans.
- Link observations to principles as supporting, contradicting or contextual evidence.
- Persist records in SQLite and visualize them in the dashboard.
- Enforce project-level relationship checks.

## Quick start

Requirements: Python 3.11+, Node.js 20+, npm.

Backend:
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cd ..
uvicorn updse_api.main:app --app-dir backend/src --reload --port 8000
```
The API creates `data/updse.db` automatically. API docs: http://localhost:8000/docs.

Dashboard:
```bash
cd dashboard
npm install
npm run dev
```
Open http://localhost:5173. Vite proxies API requests to port 8000.

Docker:
```bash
cp .env.example .env
docker compose up --build
```

## Research integrity and human safety

- Distinguish observations, interpretations, hypotheses, candidate principles and validated findings.
- Track provenance, access basis, uncertainty, scope and counterevidence.
- Do not store copyrighted complete works without authorization.
- For human research protect privacy, consent, dignity, safety and agency. Do not optimize for manipulation or compulsive engagement.
- Repeated patterns are not universal laws; require counterexamples, held-out tests and replication appropriate to the claim.

## AI coding agent

Start with `AGENT_TASK.md` and follow `AGENTS.md`. Implement one milestone at a time, run tests, and update `docs/BUILD_STATUS.md`. Paid/remote services remain opt-in.
