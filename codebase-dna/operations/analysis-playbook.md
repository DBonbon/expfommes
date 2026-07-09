# Analysis Playbook

## Purpose
Defines how repository analysis is executed: the stages, the passes within each stage, and the rules that govern every pass regardless of stage.

## The Six Stages

Discovery and synthesis are not flat. They proceed through six stages, in order. A stage does not begin until the previous stage is sufficiently complete (see "Stage exit criteria" below).

### Stage 0 — Preparation
Question: What are we investigating and how will we know when we're done?
Output: scope, boundaries, objectives, success criteria — no repository content yet.
Home: governance/plan.md, governance/charter.md

### Stage 1 — Inventory
Question: What exists?
No interpretation. No architecture. No opinions.
Output: a repository atlas — apps, modules, models, pages, endpoints, commands, workers, settings, infra, dependencies, build system, CI, containers.
Home: discovery/inventory.md (may split into multiple files per pass — see Work Packages)

### Stage 2 — Structural Reconstruction
Question: How is everything connected?
Output: layer map, dependency graph, feature map, ownership map, boundaries, interfaces.
Rule: still avoid saying "this is the architecture" — this is reconstruction, not conclusion.
Home: discovery/structure.md, discovery/dependencies.md

### Stage 3 — Behavioral Reconstruction
Question: How does one thing actually happen, end to end?
Method: pick one feature, trace it vertically through every layer it touches (e.g. HTTP -> router -> permission -> serializer -> service -> repository -> database -> response). Repeat for multiple features until patterns start to emerge.
Home: discovery/data-flow.md, discovery/runtime.md

### Stage 4 — Pattern Extraction
Question: What repeats?
Method: collect every repeated observation across Stage 1-3 outputs. Do not explain yet — only collect.
Home: synthesis/patterns.md

### Stage 5 — DNA Extraction
Question: What explains most of the patterns, with the fewest principles?
Method: compression. Observations -> patterns -> conventions -> architectural rules -> DNA principles.
Home: synthesis/architecture-rules.md, synthesis/codebase-dna.md

### Stage 6 — Validation
Question: Can I prove myself wrong?
Method: before promoting any rule to synthesis/codebase-dna.md, actively search the repository for counterexamples. A rule with unexamined exceptions is not yet a rule.
Home: synthesis/validation.md

## Stage exit criteria
A stage is "sufficiently complete" when:
- Every planned Work Package for that stage has status Complete
- state/known-unknowns.md has no open item that blocks the next stage
- No Discovery doc in the current stage is marked "Findings: TBD"

## The Seven Rules

1. Never carry raw observations forward. Every pass ends with compression into the target artifact.
2. Every pass produces an artifact. Never rely on conversation history to resume work.
3. Never revisit raw code unless needed. Read -> extract -> compress -> archive -> move on.
4. One question per pass. Never "explain the architecture." Always something narrow.
5. No synthesis until sufficient evidence exists. Patterns emerge; they are never invented.
6. Everything has a confidence level. Use operations/confidence-model.md on every claim.
7. Every conclusion links backward. DNA -> Rules -> Patterns -> Observations -> Files.

## Context budget

Maximum ~50 files read per pass before mandatory summarize-and-discard. See operations/context-management.md.

## Scope exclusions

All discovery passes exclude the codebase-dna/ folder itself.

## Pass completion checklist

A pass is complete when:
- [ ] The target artifact is updated (not just chat output)
- [ ] Findings are labeled with a confidence level
- [ ] Evidence sources are recorded
- [ ] state/progress.md and the relevant WP file are updated
- [ ] Any new unknowns are logged in state/known-unknowns.md
