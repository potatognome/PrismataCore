# KADD Proposal: Baseline Manifest and Snapshot Gate

**Status:** Proposed
**Date Submitted:** 2026-12-16
**Submitted By:** Alexandria Orchestration Guide
**Priority:** High
**Layer:** Cross-layer governance
**Owner:** Prismata Architecture Team

## Change Summary

Make the baseline manifest a required review gate and ensure every KADD review is anchored to a declared operational baseline.

## Affected KADs

- `evolution/reviews/agent/2026-12-16/prismatacore-kadd-baseline-manifest_2026-12-16.yaml`
- `evolution/reviews/agent/2026-12-16/prismatacore-kadd-review-gate-registry_2026-12-16.yaml`
- `evolution/kadd/1-definitions/1-00-documentation-discipline.yaml`
- `.github/copilot-instructions.d/kadd-workflow.md`

## Finding

The current repository defines the baseline manifest but still treats the review snapshot as a working assumption rather than a required, evidence-backed baseline gate.

## Rationale

A review without a declared snapshot baseline cannot be trusted as a valid governance decision. The repository needs a gate that formally requires the baseline and snapshot state before the review is marked valid.

## Suggested Change

- Require a baseline manifest for every review cycle.
- Declare snapshot date, repository scope, inventory counts, and review cycle in the baseline artifact.
- Fail review validity when the manifest is missing or the inventory differs from the declared baseline.

## Impact

- stronger review traceability
- deterministic promotion decisions
- reduced risk from undocumented drift

## Decision

Status: Proposed
Recommended outcome: approve and enforce as the required opening gate for the next KADD review cycle.
