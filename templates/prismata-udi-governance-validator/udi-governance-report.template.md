# UDI Governance Report

udi:
version: 1.0.0
source:
  author: prismata-udi-governance-validator
  created: 2026-12-13
  last-updated: 2026-12-13
  path: $file_path_from_repository_root

## Instructions

Use this template to record the purpose and standard output for this artifact. Replace the placeholder metadata above with the current agent name and timestamps, then describe the file's role, expected scope, and required content in general terms. Keep the heading and metadata block, but avoid carrying over repository-specific findings from prior runs.

**Target ecosystem:** PrismataCore, PrismataSDK, PrismataCorp
**Decision:** PASS

## Summary

The UDI governance validation was run against the PrismataCore repository scope using the shared validator policy in strict mode. The command completed successfully and produced the markdown and CSV output files in this folder.

## Evidence

- Markdown report: prismatacore-udi-governance-report.md
- CSV report: prismatacore-udi-governance-report.csv

## Findings

- Repository-scoped scan completed successfully.
- Critical nonconformance count: 0
- Minor nonconformance count: 0
- Result: no blocking UDI governance findings in the staged PrismataCore evidence set.

## Status

- [x] UDI scan generated successfully.
- [x] Output files written in templates for traceability.
