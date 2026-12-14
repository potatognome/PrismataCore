# PrismataCore

---

id: PRISMATACORE-README
udi: prismata.core.git.readme
version: 1.2.0
created: 2026-10-13
last updated: 2026-12-04

---

## Overview

PrismataCore is the canonical nucleus of the Prismata ecosystem.  
It defines the universal rules, schemas, identity model, and validation
framework that all other Prismata repositories depend on.

PrismataCore is **pure**, **deterministic**, and **tenantâ€‘agnostic**.  
It contains no preview engine, no SDK tooling, and no tenant metadata.

---

## Core Responsibilities

### 1. Common Metadata Framework (CMF)
PrismataCore defines the CMF envelope used to store every metadata object
in the ecosystem. CMF provides a stable, futureâ€‘proof capsule, each containing
exactly 11 fields represented in the following order:

#### The 5 *Descriptor* Fields - udi, id, kind, version, tenant
Purpose: Find what you are looking for or identify what you have
- id
- udi
- kind
- version
- tenant

#### The 5 *Semantic* Fields
Purpose: Cover all Content, Scope, Governance, Status & Metadata
- source
- metadata
- relations
- validation
- notes
- content

All Prismata metadata must conform to CMF.

### 2. Prismata Schematic Object (PSO)
PrismataCore defines a *canonical object model (COM)*, called the **PSO** runtime model, the canonical inâ€‘memory representation of CMF objects. PSO ensures deterministic loading, validation, and runtime behavior across all Prismata Compliant modules.

### 3. Universal Deterministic Identity / Universal Deterministic Identifier (UDI)
PrismataCore defines the UDI format and enforces identity rules across
the entire ecosystem. Every CMF and PSO object must include a valid UDI.

### 4. Canonical Schemas
PrismataCore provides the schema definitions required for rendering various Interface objects including:

- chromaschemes (imported from Chromaverse modules)
- colour schemes
- colour roles
- border patterns
- border roles
- panes
- ui framework
- menus
- menu items (with UDIâ€‘compliant capability field)
- headers

These *interface objects* are rendered through tooling modules that are part of the **PrismataSDK** repository.

Core also includes metaâ€‘schemas:

- manifest schema
- schema schema

### 5. Core Validators
PrismataCore includes the validator suite responsible for enforcing:

- CMF envelope correctness
- UDI correctness
- canonical schema correctness
- relations correctness
- PSO construction correctness
- UDI scan reporting across YAML/JSON/Markdown artifacts for root `udi`, singular `ref_udi`, and list `udi-ref-set` fields (`validators/scan_udi_fields.py`)
- Externally available recursive UDI candidate scanning for strict four-segment regex matches (`validators/udi_candidate_scanner.py`)

The candidate scanner accepts one folder and is always recursive. It scans
`.md`, `.json`, `.yaml`, and `.yml` files and always writes both CSV and
Markdown reports:

```bash
python -m PrismataCore.validators.udi_candidate_scanner C:\artifacts --csv-output C:\temp\udi-candidates.csv --markdown-output C:\temp\udi-candidates.md
```

Source paths are scan-relative and show at most three parent directories by
default. Use `--max-parents` to change the limit, or `--full-path` to print the
complete absolute path (which overrides `--max-parents`):

```bash
python -m PrismataCore.validators.udi_candidate_scanner C:\artifacts --max-parents 5
python -m PrismataCore.validators.udi_candidate_scanner C:\artifacts --full-path --max-parents 0
```

Python callers can use `PrismataCore.scan_udi_candidates(folder)` or
`PrismataCore.scan_and_write_udi_candidates(folder, csv_path, markdown_path)`.

These validators ensure that all metadata objects are structurally and
semantically valid before being consumed by PrismataSDK or PrismataCorp.

### Shared policy scanner wrappers

Phase 6 shared-policy wrappers are available under:

- `scripts/shared-policy-scan/`

Each wrapper invokes `validators/scan_udi_fields.py` with repository overlay and
mode selection from `validators/shared/policies`.

Examples:

```powershell
powershell -File .\scripts\shared-policy-scan\scan-prismatacore.ps1 -Mode strict
powershell -File .\scripts\shared-policy-scan\scan-alexandria.ps1 -Mode advisory
```

The shared driver also supports explicit target override:

```powershell
powershell -File .\scripts\shared-policy-scan\Invoke-SharedPolicyScan.ps1 -Repository Seshat -Mode strict -TargetPath C:\Repository\Daniel\dev_local\Seshat
```

---

## Architectural Role

PrismataCore is the **law layer** of the ecosystem:
PrismataCore â†’ PrismataSDK â†’ PrismataCorp

- Core defines the rules.
- SDK provides tools and rendering.
- Corp provides tenant content.

PrismataCore must never depend on SDK or tenant repositories.

---

## Contribution Rules

- All schemas must include a valid UDI.
- All metadata must conform to CMF.
- All runtime objects must conform to PSO.
- Core must remain deterministic and tenantâ€‘agnostic.
- No preview logic or SDK tooling may be added to this repo.

---

## License

This repository defines the canonical Prismata metadata model and may be
used by any Prismataâ€‘compatible tooling or tenant ecosystem.

---

## External References

- Metadata Frameworks -> https://www.ovaledge.com/blog/metadata-framework
- **Common Metadata Framework (CMF)** -> https://hewlettpackard.github.io/cmf/
- **Canonical Object Model (COM)** -> https://en.wikipedia.org/wiki/Canonical_model
- **Canonical Data Model (CDM)** -> https://www.bmc.com/resources/topics/canonical-data-model.html

---

## Change log

2026-10-13 - Version 1.0.0 - Initial commit of first draft
2026-11-15 - Version 1.1.0 - Add header with udi, last update and update section on Common metadata framework due to concerns over ambiguity of terminology.  Added External References.
2026-12-04 - Version 1.2.0 - Add UDI scanner/validator.
