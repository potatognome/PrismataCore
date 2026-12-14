# KADD Change Request: Layer 5 Record Population and IDs

**Status:** Actioned  
**Actioned Date:** 2026-12-14  
**Date Approved:** 2026-12-14
**Date Submitted:** 2026-11-29  
**Priority:** Medium  
**Submitted By:** KADD Knowledge Analysis

## Finding

Layer 5 policy models are mature, but operational records are sparse and nested record identity fields are not consistently required.

## Suggested Change

- Require stable `id` and `udi` fields for research and retrospective records.
- Backfill at least one validated research record and one retrospective record from current review cycle evidence.
- Enforce required-elements checks for lesson records (including LLR completeness).

## Impact

- Improves knowledge graph readiness and historical continuity.
- Reduces risk of policy-only post-implementation layers.

## Dependencies

- `evolution/kadd/5-post-implementation/5-01-research.yaml`
- `evolution/kadd/5-post-implementation/5-02-lessons-learned.yaml`
- `evolution/kadd/5-post-implementation/5-03-retrospectives.yaml`
