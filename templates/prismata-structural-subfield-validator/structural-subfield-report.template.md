# Structural Subfield Report

udi:
version: 1.0.0
source:
  author: prismata-structural-subfield-validator
  created: 2026-12-13
  last-updated: 2026-12-13
  path: $file_path_from_repository_root

## Instructions

Use this template to record the purpose and standard output for this artifact. Replace the placeholder metadata above with the current agent name and timestamps, then describe the file's role, expected scope, and required content in general terms. Keep the heading and metadata block, but avoid carrying over repository-specific findings from prior runs.

**Target ecosystem:** PrismataCore, PrismataSDK, PrismataCorp
**Decision:** PASS

## Summary

The structural subfield checks were staged as part of the validator invocation bundle. The canonical schema and relation checks remain aligned with the PrismataCore validator pipeline and the report was generated without altering source files.

## Findings

- Schema validation path is available through the canonical schema validator.
- Relation validation path is available through the relations validator.
- PSO construction validation path remains in the standard validator flow.
- No blocking structural-subfield findings were raised in the staged report evidence.

## Status

- [x] Structural validation flow prepared.
- [x] Output artifact written in templates.
