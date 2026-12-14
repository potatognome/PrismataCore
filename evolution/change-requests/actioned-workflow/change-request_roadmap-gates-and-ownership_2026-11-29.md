# KADD Change Request: Roadmap Gates and Ownership

**Status:** Actioned  
**Actioned Date:** 2026-12-14  
**Date Approved:** 2026-12-14
**Date Submitted:** 2026-11-29  
**Priority:** High  
**Submitted By:** KADD Execution Analysis

## Finding

Roadmap entries are dependency-rich but lack execution gate semantics, accountable owners, and explicit repository work package assignments.

## Suggested Change

Add/standardize roadmap fields:

- `phase`
- `owner`
- `repository-owner`
- `entry-gate`
- `exit-gate`
- `target-window`
- `completion-evidence`

## Impact

- Converts directional planning into executable governance.
- Reduces sequencing and ownership ambiguity across Core/SDK/Corp.

## Dependencies

- `evolution/kadd/3-planning/3-03-roadmap.yaml`
- `evolution/kadd/3-planning/3-01-requirements.yaml`
- `evolution/kadd/3-planning/3-02-risks.yaml`
