# Prismata UDI Compliance Policy

UDI: prismata.core.agent-instructions.udi-compliance-policy
VERSION: 1.1.0
SOURCE:
  AUTHOR: Principal
  CREATED: 2026-09-19
  LAST-UPDATED: 2026-12-01
  PATH: .github/copilot-instructions.d/compliance/udi-compliance-policy.md

## PURPOSE: Authoritative Identity Rules for All Artifact Generators, Validators, and Schemas

- This document defines the **Universal Deterministic Identifier (UDI)** system for the Prismata ecosystem.  
- All generators, validators, schema authors, and Copilot agents must follow this specification when creating,
   modifying, or validating Prismata artifacts.
- UDIs are the **single source of truth** for artifact identity across all Prismata subsystems.

## 1. Purpose

The **Universal Deterministic Identifier (UDI)** provides a consistent, deterministic, immutable addressing mechanism for all CMF artifacts.

UDIs support:

- Traceability
- Composability
- Cross-repository relationships
- Multi-tenant knowledge management
- Artifact lineage
- Knowledge analytics

A UDI identifies an artifact independently of:

- Repository location
- File path
- Storage mechanism
- Runtime implementation

---

## 2. UDI Structure

A UDI consists of exactly four segments:

**<namespace>.<scope>.<kind>.<slug>**

Valid Examples:

- prismata.kad.definitions.vision
- alexandria.prismata-kad.review.layer4-review
- seshat.prismata-kad.lesson.review-before-expansion
- alexandria.meta.schema.experiment-schema

---

## 3. Segment Definitions

### 3.1 Namespace

**NAMESPACE** identifies ownership, origin, or operational context.

Question:

- Who owns or produced this artifact?

Valid Examples:

- prismata
- alexandria
- seshat
- pharos
- kadd
- sia
- tenant-universe

Rules:

- kebab-case
- immutable after assignment
- globally unique within the ecosystem

---

### 3.2 Scope

**SCOPE** identifies the strategic domain being described, developed, measured, reviewed, or analyzed.

Question:

- What domain does this artifact contribute to?

Scopes are intentionally limited in quantity.
New artifact categories should generally become new types rather than new scopes.

---

#### Scope Characteristics

A scope should represent:

- a capability area
- a maturity domain
- a strategic concern
- a meaningful category for analytics

A scope should not merely represent:

- a file type
- a folder
- an implementation detail

---

#### Canonical Scope Examples

- meta
- capability
- interface-object
- tooling
- kad
- research
- knowledge
- observation
- decision
- governance

Valid Examples:

- prismata.kad.definitions.vision
- alexandria.meta.schema.experiment-schema
- alexandria.prismata-kad.change-request.promote-canonical-metadata
- seshat.knowledge.lesson.review-before-expansion

---

### 3.3 Kind

**KIND** identifies the classification of artifact.

Question:

- What kind of artifact is this?

The kind category is expected to grow over time.

---

### Example Kinds

- schema
- manifest
- agent-instructions
- review
- finding
- lesson
- experiment
- change-request
- adr
- milestone
- research-candidate
- knowledge-pattern
- experiment-proposal
- menu
- menu-item
- pane
- definition
- architecture
- planning
- implementation
- reference

---

### KAD Exception

KAD artifacts use:

- scope = `kad`

and:

- kind = <kad-layer-name>

Valid Examples:

- prismata.kad.definitions.vision
- prismata.kad.architecture.relationships
- prismata.kad.planning.roadmap
- prismata.kad.implementation.interfaces
- prismata.kad.reference.glossary

---

## 3.4 Slug

Slug uniquely identifies the artifact.

Question:

- Which artifact is this?

Rules:

- lowercase
- kebab-case
- deterministic
- immutable

Must not contain:

- randomness
- timestamps
- generated counters
- underscores
- uppercase letters

Valid Examples:

- vision
- layer4-review
- cross-layer-traceability
- experiment-schema
- review-before-expansion

---

# 4. Generated Artifact UDIs

Generated artifacts should preserve both:

- producer
- target domain

Structure:

<producer>.<target-scope>.<artifact-type>.<slug>

Examples:

alexandria.prismata-kad.review.layer4-review

alexandria.prismata-kad.change-request.promote-describe-primitive

seshat.prismata-kad.lesson.review-before-expansion

sia.prismata-kad.research-candidate.capability-versioning-study

These UDIs communicate:

Who generated it?

What domain it targets?

What kind of artifact it is?

Which specific artifact it is?

---

## 5. Governance Rules

### Scope Conservation

Scopes should remain relatively stable.

Preference:

Few scopes
Many kinds

A new scope should only be introduced when an artifact cannot be accurately represented using an existing strategic domain.

---

### Kind Expansion

Artifact growth should primarily occur through:

kind

rather than:

scope

---

### Immutability

Once published:

- A UDI **must never change**
- Artifact evolution is handled through **version fields**, not UDI changes
- Changing a UDI is a **breaking change** requiring a major version bump

---

## 6. Guiding Principle

Namespace identifies ownership.
Scope identifies the domain.
Kind identifies the artifact.
Slug identifies the instance.

---

## 7. Validation

**A valid UDI MUST match the following pattern:**

- ^[a-z][a-z0-9-]*\.[a-z][a-z0-9-]*\.[a-z][a-z0-9-]*\.[a-z][a-z0-9-]+$

Pattern validation confirms only structural compliance.

Validators MUST additionally verify:

- namespace validity
- scope validity
- type validity
- slug validity

---

## 8. Ordering

UDI segments *must* appear **exactly** in this order:

1. namespace  
2. scope  
3. kind  
4. slug  

**Any** deviation is invalid.

### INVALID_UDI_ORDERING examples

- `prismata.meta.slug.kind`
- `prismata.schema.meta.my-slug`
- `prismata.menu-item.menu.my-item`
- `prismata.meta.my-slug.schema`
- `prismata.review.kad.layer4-review`

These must be reported as **INVALID_UDI_ORDERING**.

---

## 9. Determinism

UDIs MUST be deterministic.
Equivalent artifacts MUST produce identical UDIs.

UDI generation MUST NOT depend upon:

- UUID
- timestamps
- counters
- hashes
- randomness
- environment-specific values

The slug MUST be derived from artifact identity rather than creation context.

---

## 10. Required Presence

Every managed artifacts MUST contain a UDI.

This requirement applies to *all artifact* types, including but not limited to:

- schemas
- manifests
- capabilities
- interface objects
- KAD artifacts
- reviews
- findings
- lessons
- experiments
- change requests
- ADRs knowledge patterns
- research candidates

Anonymous managed artifacts are prohibited.

---

## 11. Drift Classification

### Critical

Critical drift invalidates artifact identity.

- MISSING_UDI
- INVALID_UDI_PATTERN
- INVALID_UDI_ORDERING
- UDI_COLLISION
- INVALID_NAMESPACE

### High

High drift compromises artifact classification.

- INVALID_SCOPE
- INVALID_TYP*
- INVALID_SLUG
- TYPE_MISMATCH

### Medium

Medium drift indicates governance inconsistency.

- SCOPE_MISMATCH
- REDUNDANT_ID

### Low

Low drift indicates incomplete supporting metadata.

- MISSING_METADATA_NAME

---

## 12. Generator Requirements

Generators MUST:

- generate valid UDIs
- generate deterministic UDIs
- preserve existing UDIs
- prevent UDI collisions
- validate UDI ordering
- validate scope assignment
- validate kind assignment

Generators MUST NOT:

- generate anonymous artifacts
- generate duplicate UDIs
- generate non-deterministic slugs
- generate redundant identity fields

### CMF Artifacts

All CMF artifacts (JSON/YAML) MUST contain:

- id:
- udi:
- kind:
- version:
- tenant:
- source:
- metadata:
- relations:
- validation:
- notes:
- content:

### Text Artifacts

Text based artifacts SHOULD include:

- udi:
- version:
- source:

near the beginning of the document.

---

## 13. UDI Generation Procedure

Generators MUST:

1. Determine namespace.
2. Determine scope.
3. Determine kind.
4. Generate slug.
5. Assemble:

**<namespace>.<scope>.<kind>.<slug>**

6. Validate format.
7. Validate governance rules.
8. Check for collisions.

Generation rules MUST follow the applicable scope and type registries.

---

## 14. Uniqueness

- Every UDI MUST be globally unique.
- No two artifacts MAY share the same UDI.
- A UDI MUST identify exactly one artifact.

---

## 15. Scope Governance

Scopes represent strategic domains.

Valid Examples:

- meta
- capability
- interface-object
- tooling
- kad
- research
- knowledge
- observation
- decision
- governance

New scopes SHOULD be introduced rarely.
Implementations SHOULD prefer creating a new kind before creating a new scope.

A scope SHOULD represent:

- a strategic domain
- a maturity domain
- a capability area
- a meaningful analytical category

A scope SHOULD NOT represent:

- a folder
- a file type
- a storage location
- an implementation detail

---

## 16. Kind Governance

Kinds classify artifacts within a scope.

Valid Examples:

- schema
- manifest
- agent-instructions
- review
- finding
- lesson
- experiment
- change-request
- adr
- milestone
- menu
- menu-item
- pane

The kind vocabulary MAY grow over time.
Kinds **MUST** remain semantically distinct.

---

## 17. Enforcement

Generators and validators MUST reject artifacts that:

- lack a UDI
- contain an invalid UDI
- violate UDI ordering
- collide with an existing UDI
- reference an invalid scope
- reference an invalid kind
- contain a non-deterministic slug

Validators MUST classify detected violations according to the defined drift categories.

---

## 18. Compliance Statement

This specification is the authoritative UDI governance standard.
All generators, validators, repositories, templates, schemas, agents, and tooling **MUST comply with this poliy.**

A compliant UDI is:

- present
- valid
- deterministic
- immutable
- unique
- ordered
- governed

The UDI is the canonical identity and addressability mechanism for the ecosystem.
