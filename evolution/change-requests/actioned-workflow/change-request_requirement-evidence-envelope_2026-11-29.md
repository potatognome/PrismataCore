# KADD Change Request: Requirement Evidence Envelope

**Status:** Actioned  
**Actioned Date:** 2026-12-14  
**Date Approved:** 2026-12-14
**Date Submitted:** 2026-11-29  
**Priority:** High  
**Submitted By:** KADD Execution Analysis

## Finding

Requirement records do not consistently include source ADR, linked risk, roadmap mapping, verification method, and acceptance evidence.

## Suggested Change

Add required fields to requirement records:

- `source-adr`
- `linked-risk-ids`
- `roadmap-item-ids`
- `verification-method`
- `acceptance-evidence`
- `implementation-owner`

## Impact

- Enables deterministic requirement traceability and auditability.
- Improves readiness for automated completion checks.

## Dependencies

- `evolution/kadd/3-planning/3-01-requirements.yaml`
- `evolution/kadd/2-architecture/2-04-decisions.yaml`
- `evolution/kadd/3-planning/3-02-risks.yaml`
- `evolution/kadd/3-planning/3-03-roadmap.yaml`
