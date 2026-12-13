# PrismataCore Validator Agents

udi: prismata.core.agents.validator-suite-readme
version: 1.0.0
source:
  author: PrismataCore
  created: 2026-12-12
  last-updated: 2026-12-12
  path: .github/agents/README.md

## Purpose

This agent set enforces PrismataCore validator-first execution for CMF and UDI quality gates.

## Agents

1. `prismata-validator-orchestrator.agent.md`
2. `prismata-cmf-envelope-validator.agent.md`
3. `prismata-udi-governance-validator.agent.md`
4. `prismata-structural-subfield-validator.agent.md`
5. `prismata-collision-version-manager.agent.md`
6. `PRISMATA-VALIDATION-INVOCATION-PLAYBOOK.md`

## Core Validator Dependencies

- `validators/cmf_envelope_validator.py`
- `validators/udi_validator.py`
- `validators/canonical_schema_validator.py`
- `validators/relations_validator.py`
- `validators/pso_constructor_validator.py`
- `validators/pso_validator.py`
- `validators/scan_udi_fields.py`
- `validators/udi_candidate_scanner.py`
- `validators/shared_policy_loader.py`

## Principle

Validation is authoritative only when produced through the PrismataCore validator pipeline and traceable to repository evidence.
