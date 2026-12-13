# Prismata Validation Invocation Playbook

udi: prismata.core.agents.validation-invocation-playbook
version: 1.0.0
source:
  author: PrismataCore
  created: 2026-12-12
  last-updated: 2026-12-12
  path: .github/agents/PRISMATA-VALIDATION-INVOCATION-PLAYBOOK.md

## Purpose

Provide a deterministic run sequence for CMF and UDI structural validation in PrismataCore.

## Agent Execution Order

1. `prismata-cmf-envelope-validator`
2. `prismata-udi-governance-validator`
3. `prismata-structural-subfield-validator`
4. `prismata-collision-version-manager`
5. `prismata-validator-orchestrator` (summary and gate decision)

## Required Runtime Inputs

- `<TARGET_PATH>`
- `<REPO_SCOPE>` (`core`, `sdk`, `corp`)
- `<MODE>` (default: `strict`)
- optional `<BASELINE_INDEX>` for version-drift evaluation

## Standard Validator Commands

```bash
# UDI field scan
python -m PrismataCore.validators.scan_udi_fields <TARGET_PATH> -o

# UDI candidate scan
python -m PrismataCore.validators.udi_candidate_scanner <TARGET_PATH>
```

For file-level CMF execution flows, load CMF and apply:

- `validate_cmf_envelope(cmf)`
- `validate_udi(cmf, <REPO_SCOPE>)`
- if `cmf["kind"] == "schema"` then `validate_canonical_schema(cmf)`
- `validate_relations(cmf, known_udis)`
- CMF to PSO conversion and PSO validation

## Blocking Gates

The cycle is `BLOCKED` when any of the following is true:

- CMF envelope failure
- UDI format or scope failure
- Duplicate root UDI
- Required known-kind subfield failure
- Relation target integrity failure
- CMF-to-PSO or PSO validation failure
- Version regression or unversioned structural change (strict mode)

## Outputs

1. `validation-summary`
2. `cmf-envelope-report`
3. `udi-governance-report`
4. `structural-subfield-report`
5. `collision-version-report`
6. `final-gate-decision` (`PASS` or `BLOCKED`)
