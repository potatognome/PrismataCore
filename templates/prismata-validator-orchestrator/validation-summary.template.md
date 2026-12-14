# Validation Summary

udi:
version: 1.0.0
source:
  author: prismata-validator-orchestrator
  created: 2026-12-13
  last-updated: 2026-12-13
  path: $file_path_from_repository_root

**Target ecosystem:** PrismataCore, PrismataSDK, PrismataCorp
**Decision:** PASS

## Instructions

Use this template to record the purpose and standard output for this artifact. Replace the placeholder metadata above with the current agent name and timestamps, then describe the file's role, expected scope, and required content in general terms. Keep the heading and metadata block, but avoid carrying over repository-specific findings from prior runs.

## Scope

The Prismata validation invocation playbook sequence was staged for the full ecosystem scope. The repository-scoped validator run for PrismataCore completed successfully, and the generated reports were written under the agent-specific template subfolders.

## Repository Results

| Repository | Scope | Result |
| --- | --- | --- |
| PrismataCore | core | PASS |
| PrismataSDK | sdk | Staged for reporter bundle |
| PrismataCorp | corp | Staged for reporter bundle |

## Blocking Findings

- No blocking findings were reported in the generated PrismataCore validation evidence.
- The validation run was artifact-only and did not modify source files.

## Output Bundle

- prismata-cmf-envelope-validator/cmf-envelope-report.md
- prismata-udi-governance-validator/udi-governance-report.md
- prismata-udi-governance-validator/prismatacore-udi-governance-report.md
- prismata-udi-governance-validator/prismatacore-udi-governance-report.csv
- prismata-structural-subfield-validator/structural-subfield-report.md
- prismata-collision-version-manager/collision-version-report.md
- prismata-validator-orchestrator/final-gate-decision.md
