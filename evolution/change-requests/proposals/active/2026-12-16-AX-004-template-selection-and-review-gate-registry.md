# KADD Proposal: Template Selection and Review Gate Registry

**Status:** Proposed
**Date Submitted:** 2026-12-16
**Submitted By:** Alexandria Orchestration Guide
**Priority:** High
**Layer:** Review operations and governance evidence
**Owner:** Prismata Architecture Team

## Change Summary

Require explicit template selection and gate registry evidence for every review decision so the process is consistent, reproducible, and defensible.

## Affected KADs

- `evolution/reviews/agent/2026-12-16/prismatacore-kadd-review-gate-registry_2026-12-16.yaml`
- `evolution/reviews/agent/2026-12-16/prismatacore-kadd-promotion-readiness-register_2026-12-16.yaml`
- `.github/copilot-instructions.d/kadd-workflow.md`
- `evolution/kadd/1-definitions/1-00-documentation-discipline.yaml`

## Finding

The repository now defines the review gates and readiness ledger, but the review process still depends too much on manual interpretation and template selection conventions rather than a required operating record.

## Rationale

A review decision is only as strong as the evidence that underpins it. Explicit gate declarations and template selection reduce ambiguity and make the review process reproducible.

## Suggested Change

- Require the selected template and version to be declared in the review workflow.
- Require every gate to reference evidence and pass criteria.
- Require the readiness register to be updated before a promotion decision is accepted.

## Impact

- reproducible governance decisions
- clearer audit trail
- reduced review ambiguity

## Decision

Status: Proposed
Recommended outcome: approve and treat the gate registry and template selection as mandatory operational controls for the next KADD review cycle.
