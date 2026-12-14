# Collision and Version Report

udi:
version: 1.0.0
source:
  author: prismata-collision-version-manager
  created: 2026-12-13
  last-updated: 2026-12-13
  path: /templates/prismata-collision-version-manager/collision-version-report.template.md

## Instructions

Use this template to record the purpose and standard output for this artifact. Replace the placeholder metadata above with the current agent name and timestamps, then describe the file's role, expected scope, and required content in general terms. Keep the heading and metadata block, but avoid carrying over repository-specific findings from prior runs.

**Target ecosystem:** PrismataCore, PrismataSDK, PrismataCorp
**Decision:** PASS

## Summary

The collision and version governance pass was included in the validation invocation bundle. The output captures the default validation flow without changing any existing repository files.

## Findings

- No duplicate root UDI values were raised in the staged evidence for the repository-scoped validation run.
- No version regression or unversioned structural drift blockers were reported in the generated evidence.
- The output is artifact-only and stored under the agent-named templates subfolder.

## Status

- [x] Collision checks prepared.
- [x] Version checks recorded.
- [x] Output artifact created in templates.
