# KADD Proposal: Record Conformance Enforcement

**Status:** Actioned
**Date Submitted:** 2026-12-14
**Actioned Date:** 2026-12-16
**Submitted By:** Alexandria Orchestration Guide
**Priority:** High
**Layer:** Planning and governance metadata
**Owner:** Prismata Architecture Team

## Change Summary

Enforce the required governance metadata on every concrete KADD record so the declared field contract matches actual document instances before a record can be treated as review-ready.

## Affected KADs

- `evolution/kadd/2-architecture/2-03-relationships.yaml`
- `evolution/kadd/3-planning/3-01-requirements.yaml`
- `evolution/kadd/3-planning/3-02-risks.yaml`
- `evolution/kadd/3-planning/3-03-roadmap.yaml`
- `evolution/kadd/5-post-implementation/5-01-research.yaml`
- `evolution/kadd/5-post-implementation/5-02-lessons-learned.yaml`
- `evolution/kadd/5-post-implementation/5-03-retrospectives.yaml`

## Finding

Several concrete KADD records omit fields the governing sections declare as required, and `validation.review-status` and related metadata vary across otherwise similar records.

## Rationale

A governance contract is only usable when the instance data conforms to it. The review flagged inconsistent IDs, UDI/tenant handling, and missing review-state values, which undermines automated validation and reviewer trust.

## Suggested Change

- Define a per-record required-field checklist for each KADD layer and record type.
- Add a validator that fails when any required field is absent or null for a production record.
- Normalize the identifier and tenant conventions across the canonical set.
- Require a pass/fail record conformance result before any KADD file is marked as `reviewed`, `approved`, or `promotion-ready`.
- Treat null or partially populated `validation.review-status` values as a validation failure, not as an acceptable default.

## Impact

- eliminates silent metadata drift
- improves machine-checkable governance enforcement
- reduces ambiguity for review and archival workflows
- makes record readiness evidence explicit instead of inferred

## Decision

Status: Proposed
Recommended outcome: approve as a required validation gate for all KADD records before the next review or promotion decision.



