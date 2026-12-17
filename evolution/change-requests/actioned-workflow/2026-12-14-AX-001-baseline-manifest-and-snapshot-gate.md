# KADD Proposal: Baseline Manifest and Snapshot Gate

**Status:** Actioned
**Date Submitted:** 2026-12-14
**Actioned Date:** 2026-12-16
**Submitted By:** Alexandria Orchestration Guide
**Priority:** High
**Layer:** Cross-layer governance
**Owner:** Prismata Architecture Team

## Change Summary

Create a canonical baseline manifest for the current KADD snapshot and require inventory-level validation before any promotion or review decision is considered valid.

## Affected KADs

- `evolution/kadd/1-definitions/1-00-documentation-discipline.yaml`
- `evolution/kadd/1-definitions/1-01-vision.yaml`
- `evolution/kadd/2-architecture/2-01-systems.yaml`
- `evolution/kadd/3-planning/3-01-requirements.yaml`
- `evolution/kadd/3-planning/3-03-roadmap.yaml`
- `evolution/kadd/5-post-implementation/5-01-research.yaml`
- `evolution/kadd/9-reference/9-03-references.yaml`
- `.github/copilot-instructions.d/kadd-workflow.md`

## Finding

The current KADD collection is inventory-complete but lacks an authoritative baseline manifest that declares the snapshot reference, source classification, inventory counts, exclusion policy, prior review path, and approval state for the review cycle.

## Rationale

Promotion-grade reviews require a deterministic starting point. Without an approved manifest, the repository cannot prove whether a review is evaluating the current snapshot, a partial subset, or a working tree with undocumented drift.

## Suggested Change

- Add a canonical baseline manifest under `evolution/reviews/` or `evolution/kadd/` that records:
  - repository and branch
  - snapshot date and commit SHA or source reference
  - artifact counts by layer
  - source classifications and exclusions
  - prior review path and baseline acceptance state
  - approval status and reviewer identity
- Require the manifest to be generated before any review or promotion decision is marked valid.
- Add a validation rule that fails when the manifest is missing or when the reviewed inventory does not match the declared baseline.
- Record the manifest path in the review report and the promotion-readiness ledger.

## Impact

- stronger review traceability
- deterministic promotion decisions
- faster delta validation across governance cycles
- reduced risk of false confidence from unversioned working-tree review

## Decision

Status: Proposed
Recommended outcome: approve for implementation and enforce before the next canonical KADD promotion.



