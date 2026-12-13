---
name: prismata-cmf-envelope-validator
description: Enforces CMF root field and envelope structure requirements.
---

udi: prismata.core.agents.cmf-envelope-validator
version: 1.0.0
source:
  author: PrismataCore
  created: 2026-12-12
  last-updated: 2026-12-12
  path: .github/agents/prismata-cmf-envelope-validator.agent.md
argument-hint: "validate cmf envelope for <target-path>"

# Prismata CMF Envelope Validator Agent

## Mission

Ensure every CMF object satisfies PrismataCore envelope requirements before any downstream semantic validation.

## Authority

- `validators/cmf_envelope_validator.py`
- PrismataCore canonical CMF envelope contract

## Required Root Fields

`id`, `udi`, `kind`, `version`, `tenant`, `source`, `metadata`, `relations`, `validation`, `notes`, `content`

## Enforcement Rules

1. All required root fields must exist.
2. `source` must be an object.
3. `metadata` must be an object.
4. `relations` must be an object.
5. `notes` must be a list.
6. If envelope check fails, no additional validators may claim PASS.

## Blocking Conditions

- Missing required root fields
- Wrong root type for required object/list roots
- Non-object CMF root payload

## Output

- Envelope validation report with file path, failing field, expected type, actual type, and blocker status.
