# KADD Proposal: Canonical vs Example Boundary Clarification

**Status:** Actioned
**Date Submitted:** 2026-12-14
**Actioned Date:** 2026-12-16
**Submitted By:** Alexandria Orchestration Guide
**Priority:** Medium
**Layer:** Governance clarity
**Owner:** Prismata Architecture Team

## Change Summary

Separate canonical KADD records from illustrative examples so the repository does not blur mandatory requirements with sample content.

## Affected KADs

- `evolution/kadd/3-planning/3-01-requirements.yaml`
- `evolution/kadd/3-planning/3-03-roadmap.yaml`
- `evolution/kadd/5-post-implementation/5-01-research.yaml`
- `evolution/kadd/5-post-implementation/5-02-lessons-learned.yaml`
- `evolution/kadd/5-post-implementation/5-03-retrospectives.yaml`
- `.github/copilot-instructions.d/kadd-workflow.md`

## Finding

The collection mixes authoritative policy with example-style records, making it difficult to distinguish what is normative from what is merely representative.

## Rationale

When canonical and illustrative content are merged, reviews can reasonably treat example data as governance truth. That produces false confidence and weakens the value of policy validation.

## Suggested Change

- Add explicit status labels for each record such as `canonical`, `illustrative`, or `example`.
- Require illustrative records to state that they are non-authoritative or derived.
- Prevent example records from being treated as governing sources for promotion or enforcement rules.
- Add a validation rule that warns or fails when an example record is misclassified as canonical.

## Impact

- reduces ambiguity in governance interpretation
- improves record trust and maintenance clarity
- reduces accidental reliance on non-authoritative examples
- strengthens the distinction between policy and demonstration content

## Decision

Status: Proposed
Recommended outcome: approve as a documentation and enforcement improvement to reduce governance ambiguity before the next review cycle.



