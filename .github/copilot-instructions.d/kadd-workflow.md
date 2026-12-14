# KADD Change Proposal and Archive Workflow

Last Updated: 2026-12-14

The KADD governance workflow is a repeatable review cycle for proposals, reviews, implementation, and archival decisions.

## Operating Model

- KAD files in `evolution/kadd/` are the architectural knowledge reference set.
- `evolution/change-requests/` and `evolution/reviews/` are the operational governance workspaces for proposals and review records.
- Every proposal or review artifact must preserve a clear status and archival destination.

## Required Lifecycle

1. Proposal creation in `evolution/change-requests/proposals/active/`.
2. Review documentation in `evolution/reviews/` or inline within the proposal.
3. Decision update indicating one of: Proposed, In Review, Changes Requested, Approved, Actioned, Archived, Rejected.
4. Once implementation is complete, mark the proposal `Status: Actioned` and file it in `evolution/change-requests/actioned-workflow/`.
5. Retain accepted or superseded artifacts with their change-request or review records for traceability.

## Required Review Gates

Every KADD change must satisfy the following gates before promoting a proposal or making a governance decision:

- Baseline and inventory validation must be complete before review execution.
- Affected KADs, lifecycle scope, and dependency boundaries must be identified explicitly.
- Review provenance, document owner, and template selection must be recorded.
- Scoring method and gating rules must be versioned and applied consistently.
- Promotion decisions require authoritative evidence from Seshat or an equivalent repository record; otherwise the status remains `BLOCKED`.
- If any required gate is missing, the proposal is not considered review-ready.

## Required Conformance and Readiness Controls

- Every KADD record instance must declare the fields required by its governing section; missing values fail the review gate.
- A proposal is not review-ready until the affected record set has passed the record-conformance check for ownership, lifecycle, evidence, and provenance metadata.
- The review-gate registry is the canonical record of required gates, pass criteria, and evidence sources for each governance decision.
- The promotion-readiness register is the operational ledger used to record status, evidence, gate outcomes, and acceptance conditions for KADD promotion.
- Canonical KADD records are authoritative. Example, derived, or illustrative records must be clearly labeled and never treated as the canonical source of truth.

## Documentation Rules

- Maintain current status in the document header.
- Record owner, review date, and decision rationale.
- Distinguish between a recommendation and the final decision.
- When a proposal is approved and implemented, mark it `Actioned` and file it under `evolution/change-requests/actioned-workflow/`.
- Preserve prior versions in historical archives when the document materially changes.
    - Run the reference-validation pass for glossary, appendices, and references during each review cycle.

## KADD Review Practices

- Proposals should identify impacted KADs, dependencies, risk, and owner.
- Reviews should assess evidence, governance fit, and archive implications.
- Implementations should update the proposal record and status notes once completed.
- Archival should record what was adopted, superseded, or rejected and why.

## Templates

Use the templates under `evolution/reviews/agent/templates/` for standard workflow entries:

- `review-template.md`
- `archive-template.md`

## Governance Principle

The value of KADD is not only in creating documents; it is in preserving a disciplined chain of review, decision, implementation, actioning, and archival memory.

## Practical Rule

Approved or implemented work should be moved into `evolution/change-requests/actioned-workflow/` once the action is complete. The actioned folder is the operational home for closed governance work, while the KAD collection in `evolution/kadd/` remains the architectural knowledge reference set.
