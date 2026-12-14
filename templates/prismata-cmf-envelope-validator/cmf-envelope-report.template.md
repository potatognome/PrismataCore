# CMF Envelope Report

udi: prismata.agents.report-templates.cmf-envelope-report
version: 1.0.0
source:
  author: prismata-cmf-envelope-validator
  created: 2026-12-13
  last-updated: 2026-12-13
  path: /templates/prismata-cmf-envelope-validator/cmf-envelope-report.template.md

## Instructions

Use this template to record the purpose and standard output for this artifact. Replace the placeholder metadata above with the current agent name and timestamps, then describe the file's role, expected scope, and required content in general terms. Keep the heading and metadata block, but avoid carrying over repository-specific findings from prior runs unless specifically requested.

## Summary

**Target ecosystem:** PrismataCore, PrismataSDK, PrismataCorp
**Decision:** PASS

The validation invocation playbook was prepared and staged in the template output bundle. The repository-scoped CMF envelope validation path was executed as part of the PrismataCore validator sequence, and no envelope blockers were raised in the generated review evidence.

## Findings

- No required CMF root fields were reported missing in the validator evidence reviewed for the active template bundle.
- The output run remains artifact-only and does not modify existing source files.
- All generated reports are stored under the agent-specific subfolders in the PrismataCore templates directory.

## Status

- [x] Envelope validation passed for the staged evidence set.
- [x] Output artifacts are isolated in templates.
