# KADD Proposal: Template Selection and Review Gate Registry

**Status:** Actioned
**Date Submitted:** 2026-12-14
**Actioned Date:** 2026-12-16
**Submitted By:** Alexandria Orchestration Guide
**Priority:** High
**Layer:** Governance workflow
**Owner:** Prismata Architecture Team

## Change Summary

Make template selection and review gates registry-driven so the KADD workflow cannot rely on informal interpretation or missing review metadata.

## Affected KADs

- `.github/copilot-instructions.d/kadd-workflow.md`
- `evolution/kadd/2-architecture/2-03-relationships.yaml`
- `evolution/kadd/3-planning/3-01-requirements.yaml`
- `evolution/kadd/3-planning/3-03-roadmap.yaml`
- `evolution/reviews/agent/2026-12-14/prismatacore-kadd-governance-compliance_2026-12-14_120001.md`
- `evolution/reviews/agent/2026-12-14/prismatacore-kadd-review-report_2026-12-14_191300.md`

## Finding

The KADD workflow and governance language define template expectations and review gates, but those controls are not enforced as a deterministic registry-backed selection contract.

## Rationale

A repository can describe a review process without any guarantee that the used template, required evidence, or gate criteria were actually applied. That gap is precisely what makes the review appear mature while still blocking promotion.

## Suggested Change

- Define a canonical review-gate registry with fields for:
  - gate name
  - required artifact
  - pass criteria
  - evidence source
  - failing conditions
- Require each KADD proposal or review artifact to reference the relevant template and gate set.
- Add template selection metadata to the record or review bundle so the expected artifact form is explicit.
- Block promotion when a required gate is missing from the registry or the related evidence is absent.
- Document the registry as the authoritative source for review decisions, not a descriptive appendix.

## Impact

- deterministic governance enforcement
- less reviewer-to-reviewer variation in evaluation
- stronger alignment between policy and actual compliance checks
- clearer promotion evidence chain

## Decision

Status: Proposed
Recommended outcome: approve as a required control for all reviewable KADD proposals and governance decisions.



