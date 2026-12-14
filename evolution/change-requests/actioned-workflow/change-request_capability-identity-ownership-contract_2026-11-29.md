# KADD Change Request: Capability Identity Ownership Contract

**Status:** Actioned  
**Actioned Date:** 2026-12-14  
**Date Approved:** 2026-12-14
**Date Submitted:** 2026-11-29  
**Priority:** High  
**Submitted By:** KADD Foundation Analysis

## Finding

Capability identity terminology and ownership splits between Core definitions and SDK implementation are not explicit enough for consistent interpretation.

## Suggested Change

- Define an explicit Core-owned capability identity contract.
- Define SDK-owned implementation responsibilities that conform to the Core contract.
- Normalize glossary treatment for `Capability UDI` and `Manifest UDI`.

## Impact

- Removes ownership ambiguity.
- Prevents duplicate/competing identity implementations.

## Dependencies

- `evolution/kadd/1-definitions/1-03-concepts.yaml`
- `evolution/kadd/2-architecture/2-02-subsystems.yaml`
- `evolution/kadd/9-reference/9-01-glossary.yaml`
