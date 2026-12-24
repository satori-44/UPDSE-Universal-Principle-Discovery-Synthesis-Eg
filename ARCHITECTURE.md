# UPDSE Architecture

UPDSE separates source evidence, extracted observations, candidate explanations, validated principles and synthesized methods. Each record has a stable identifier and provenance links.

## Core entities

- ResearchProject: domain, question, objectives, constraints and status.
- SourceRecord: metadata, modality, rights/access status and provenance.
- Observation: traceable statement about a source, extraction method and confidence.
- PrincipleCandidate: proposed mechanism, scope, predictions, assumptions and falsifiers.
- EvidenceRecord: supporting, contradicting or contextual evidence.
- Experiment: protocol, variables, controls, data split, outcome and reproducibility record.
- ValidatedPrinciple: candidate that passed predeclared validation criteria within an explicit scope.
- Synthesis: new method generated from one or more supported principles.
- Evaluation: comparison against baselines using predefined metrics.

## Research pipeline

Objective → Discovery → Deconstruction → Fundamental Investigation → Pattern Analysis → Principle Discovery → Experiment → Synthesis → Performance Evaluation → Meta-learning.

Stages must expose inputs, outputs, configuration, provenance, status, logs and errors. They should be independently executable and replaceable.

## Evidence discipline

A claim must be labeled observation, interpretation, hypothesis or validated result. Confidence must include uncertainty. Validation should include held-out data, counterexamples, alternative explanations and prospective tests where feasible.

## Tool adapters

Adapters provide capability contracts for discovery, documents, audio, video, code, embeddings, graph analysis, statistics, causal inference, simulation, synthesis and evaluation. The core must not depend on one vendor.

## Human-centered constraints

Research involving people requires purpose limitation, data minimization, consent where applicable, privacy and transparent use. Human attention is not an unconstrained optimization target. Preserve agency and wellbeing.
