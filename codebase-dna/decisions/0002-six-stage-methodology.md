# ADR-0002 — Adopt Six-Stage Discovery Methodology

## Status
Accepted

## Context
The original design split work into Discovery (facts) and Synthesis (meaning). In practice, Discovery bundles several distinct activities with different evidence requirements.

## Decision
Discovery and Synthesis are restructured into six sequential stages: Preparation, Inventory, Structural Reconstruction, Behavioral Reconstruction, Pattern Extraction, DNA Extraction, Validation. A stage does not begin until the previous stage's Work Packages are complete.

## Rationale
- Separates "what exists" from "how is it connected" from "how does it behave."
- Adds an explicit Validation stage to close a common failure mode: rules promoted without checking for exceptions.
- Maps directly onto existing folder boundaries — only validation.md and stage labels on WPs are new.

## Consequences
- WP-001 is split into WP-001a-d rather than one monolithic inventory pass.
- New file: synthesis/validation.md holds Stage 6 output.
- Every future Work Package must declare which stage it belongs to.

## Alternatives considered
- Keep the flat Discovery/Synthesis split: rejected.
- Skip formal Validation: rejected — most commonly skipped step in architecture recovery.
