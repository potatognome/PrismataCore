# KADD Proposal: Provenance and Lineage Registry

**Status:** Actioned
**Date Submitted:** 2026-12-14
**Actioned Date:** 2026-12-16
**Submitted By:** Alexandria Orchestration Guide
**Priority:** High
**Layer:** Governance and traceability
**Owner:** Prismata Architecture Team

## Change Summary

Standardize provenance metadata and require a single lineage registry so the KADD collection can prove who reviewed each record, what state it is in, and what evidence supports the current review decision.

## Affected KADs

- `evolution/kadd/1-definitions/1-01-vision.yaml`
- `evolution/kadd/1-definitions/1-07-artifact-governance.yaml`
- `evolution/kadd/2-architecture/2-03-relationships.yaml`
- `evolution/kadd/2-architecture/2-05-repository-structure.yaml`
- `evolution/kadd/5-post-implementation/5-01-research.yaml`
- `evolution/kadd/5-post-implementation/5-02-lessons-learned.yaml`
- `evolution/kadd/5-post-implementation/5-03-retrospectives.yaml`
- `evolution/kadd/9-reference/9-03-references.yaml`

## Finding

The governance intent around provenance is present, but the actual instance metadata remains uneven. Review timestamps, tenant states, last review fields, and review-status values are not consistently populated across Layer 1, Layer 2, and Layer 5 records.

## Rationale

The review cannot be trusted as a promotion-grade evidence chain if the lineage of a record cannot be reproduced from the metadata itself. Provenance is the minimum needed for auditable governance decisions.

## Suggested Change

- Define a canonical provenance schema for every KADD record including:
  - `source` fields and derived origin
  - `tenant` and canonical/illustrative status
  - `last-agent-review`, `next-agent-review`, and `review-status`
  - owner, review path, and approval evidence
- Create a registry check that confirms every record satisfies the required provenance fields.
- Require a non-null review state and an explicit lineage record before a record can be promoted or archived.
- Publish the registry as the authoritative provenance standard for the KADD collection.

## Impact

- stronger auditability
- reliable review traceability
- better evidence preservation for promotion decisions
- fewer silent inconsistencies across governance records

## Decision

Status: Proposed
Recommended outcome: approve and implement as a required traceability gate for the next KADD review cycle.



