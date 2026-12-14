# KADD Change Request: Reference Provenance Envelope

**Status:** Actioned  
**Actioned Date:** 2026-12-14  
**Date Approved:** 2026-12-14
**Date Submitted:** 2026-11-29  
**Priority:** Medium  
**Submitted By:** KADD Knowledge Analysis

## Finding

Layer 9 references are broad but do not consistently include citation-grade provenance fields.

## Suggested Change

Add required provenance fields to reference entries:

- `source-locator`
- `publication-date`
- `version-or-edition`
- `accessed-date`
- `canonicality`
- `dependent-kad-ids`

## Impact

- Strengthens long-term auditability and reproducibility.
- Improves reference quality for review and governance workflows.

## Dependencies

- `evolution/kadd/9-reference/9-03-references.yaml`
- `evolution/kadd/9-reference/9-01-glossary.yaml`
- `evolution/kadd/9-reference/9-02-appendices.yaml`
