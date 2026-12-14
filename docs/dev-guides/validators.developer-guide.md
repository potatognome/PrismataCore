udi: prismata.core.dev-guide.validators
version: 1.0.0
source:
  author: Principal
  created: 2026-12-12
  last-updated: 2026-12-12
  path: docs/dev-guides/validators.developer-guide.md

# PrismataCore Validators Developer Guide

## Purpose

This guide explains how to run and extend PrismataCore validators, including
the shared-policy scanner flow introduced for cross-repository CMF/UDI
enforcement.

## Validator Components

- `validators/cmf_envelope_validator.py` â€” CMF root-field validation
- `validators/udi_validator.py` â€” UDI pattern and repository scope validation
- `validators/relations_validator.py` â€” relation reference validation
- `validators/canonical_schema_validator.py` â€” schema structure checks
- `validators/scan_udi_fields.py` â€” recursive UDI/ref_udi/udi-ref-set scanning
- `validators/shared_policy_loader.py` â€” shared policy contract + mode + overlay loader
- `validators/udi_candidate_scanner.py` â€” broad regex candidate scanning

## Shared Policy Files

Shared runtime policy inputs are stored in:

- `validators/shared/policies/profile.contract.yaml`
- `validators/shared/policies/modes/*.yaml`
- `validators/shared/policies/overlays/*.yaml`

Policy selection is applied in `scan_udi_fields.py` using:

- `--policy-root`
- `--repository`
- `--mode strict|advisory`

Strict mode exits non-zero on any detected nonconformance in scoped paths.

## Common Commands

Run scanner directly:

```powershell
python validators/scan_udi_fields.py C:\Repository\Daniel\dev_local\PrismataCore -o --policy-root validators/shared/policies --repository PrismataCore --mode strict --output terminal --table-mode full
```

Run convenience wrappers:

```powershell
powershell -File .\scripts\shared-policy-scan\scan-prismatacore.ps1 -Mode strict
powershell -File .\scripts\shared-policy-scan\scan-alexandria.ps1 -Mode advisory
```

Run targeted tests:

```powershell
python tests/test_scan_udi_fields.py
python tests/test_shared_policy_loader.py
```

## Adding a New Overlay

1. Add a new overlay file under `validators/shared/policies/overlays/`.
2. Keep the document CMF-compliant with `kind: validator-profile`.
3. Set `content.repository`, `allowed_namespaces`, `enforced_paths`, and `excluded_paths`.
4. Validate by running:
   - `python validators/shared_policy_loader.py --policy-root validators/shared/policies`
   - `python tests/test_shared_policy_loader.py`
5. Run a scanner pass using the new overlay + strict mode.

## Development Rules

- Keep policy files deterministic and repository-agnostic where possible.
- Use `ref_udi` for references and `udi` for artifact identity.
- Avoid widening strict scopes without a clear governance decision.
- Treat intentional-invalid fixture paths as advisory scope unless explicitly approved otherwise.

