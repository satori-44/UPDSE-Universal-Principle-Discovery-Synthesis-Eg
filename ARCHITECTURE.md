# UPDSE Architecture

## System boundaries

UPDSE separates source evidence, extracted observations, candidate explanations, validated principles, and synthesized methods. Each layer has stable identifiers and provenance links.

## Core entities

- **ResearchProject**: domain, question, objectives, constraints, status.
- **SourceRecord**: source metadata, modality, rights status, provenance, access timestamp.
- **Artifact**: a permitted representation or derived feature set associated with a source.
- **Observation**: a traceable statement about an artifact, with method and confidence.
- **Pattern**: a repeated relationship across observations, including exceptions.
- **PrincipleCandidate**: proposed general mechanism, scope, predictions, and falsifiers.
- **EvidenceRecord**: supporting or contradicting evidence, method, and source links.
- **Experiment**: protocol, variables, controls, dataset split, outcome, reproducibility data.
- **ValidatedPrinciple**: a candidate that passed predeclared validation criteria; always scope-bounded.
- **Synthesis**: a new method or design generated from one or more principles.
- **Evaluation**: comparison against baselines using predefined metrics.

## Research pipeline

Scope → Discover → Acquire → Extract → Compare → Induce → Model → Validate → Synthesize → Review.

Stages are independently executable, observable, retryable, and replaceable. A stage must expose inputs, outputs, configuration, provenance, status, logs, and errors.

## Evidence discipline

A claim must identify whether it is an observation, interpretation, hypothesis, or validated result. Confidence is calibrated and accompanied by uncertainty. Validation should include held-out data, counterexamples, alternative explanations, and prospective tests when feasible.

## Modular tool layer

Adapters expose capability contracts rather than binding the core engine to a specific vendor. Planned categories include search and bibliographic discovery, document parsing, speech-to-text, video analysis, audio feature extraction, computer vision, code analysis, embeddings, graph analytics, statistical modeling, causal inference, experiment orchestration, and visualization.

## Human-centered constraints

Research involving people requires purpose limitation, data minimization, consent where applicable, privacy protection, and transparent use. The engine must not treat attention capture or behavioral manipulation as an unconstrained optimization target.
