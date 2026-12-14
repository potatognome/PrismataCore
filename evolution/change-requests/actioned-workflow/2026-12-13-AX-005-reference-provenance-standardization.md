# KADD Change Request: Reference Provenance Standardization

**Status:** Actioned  
**Actioned Date:** 2026-12-14  
**Date Submitted:** 2026-12-13  
**Submitted By:** Alexandria Orchestration Guide  
**Priority:** Medium  
**Impacted repository:** PrismataCore  
**Ownership layer:** Layer 9 reference governance

## Change Summary

Normalize the provenance and canonicality of references so that source status, authority, and evidence lineage are explicit and consistent.

## Finding

Reference records are informative but not uniformly classified by source authority, canonicality, or evidence lineage; this weakens cross-layer trust and review confidence.

## Suggested Change

- Require each reference to declare a provenance class and authority status.
- Distinguish canonical, derivative, and draft references explicitly.
- Add source quality and retrieval metadata where needed.
- Standardize the review requirements for reference endorsements and legacy usage.

## Impact

- Improves knowledge assurance and reference quality.
- Supports cleaner governance and review decisions.
- Preserves the canonical status of sources without misclassifying incidental references.

## Dependencies

- `PrismataCore/evolution/kadd/9-reference/`
- `PrismataCore/evolution/kadd/1-definitions/`

## Validation

- [ ] Proposal complete and clear
- [ ] Provenance and canonicality semantics defined
- [ ] Source authority expectations assessed
