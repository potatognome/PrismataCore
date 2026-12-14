"""
PrismataCore â€” PSO (Prismata Schematic Object)

The PSO is the canonical runtime representation of any CMF object.
It is schemaâ€‘agnostic, deterministic, and stable across schema evolution.

CMF = storage capsule
PSO = runtime capsule

All PrismataCore validators operate on CMF and PSO envelopes.
All SDK tools consume PSO objects.
Tenants store CMF objects only.
"""

from dataclasses import dataclass
from typing import Optional, List, Dict


# ------------------------------------------------------------
# Envelope Subâ€‘Objects
# ------------------------------------------------------------

@dataclass
class SourceInfo:
    """Provenance information for CMF objects."""
    path: str
    repo: str
    imported_at: str


@dataclass
class MetadataInfo:
    """Humanâ€‘readable metadata for CMF/PSO objects."""
    name: str
    description: Optional[str]
    tags: List[str]


@dataclass
class RelationsInfo:
    """UDIâ€‘based dependency relationships."""
    depends_on: List[str]
    provides: List[str]
    conflicts_with: List[str]


def relation_udis(value) -> List[str]:
    """Flatten either legacy list or canonical udi-ref-set relation values."""
    if isinstance(value, list):
        return value
    if isinstance(value, dict) and set(value) == {"udi-ref-set"}:
        udis = value["udi-ref-set"]
        if isinstance(udis, list):
            return udis
    raise ValueError(
        "Relation value must be a list or object containing udi-ref-set"
    )


def reference_udi(value) -> str:
    """Flatten singular or udi-ref-set-wrapped schema references."""
    if isinstance(value, str):
        return value
    if isinstance(value, dict) and set(value) == {"udi-ref-set"}:
        udis = value["udi-ref-set"]
        if isinstance(udis, list) and len(udis) == 1 and isinstance(udis[0], str):
            return udis[0]
    raise ValueError("Reference must be a string or a single-item udi-ref-set")


def source_info(src: Dict) -> SourceInfo:
    imported_at = src.get("imported_at")
    if imported_at is None:
        imported_at = src.get("last-updated")
    if imported_at is None:
        imported_at = src.get("created")
    if imported_at is None:
        imported_at = ""
    else:
        imported_at = str(imported_at)

    return SourceInfo(
        path=str(src.get("path", "")),
        repo=str(src.get("repo", "PrismataCore")),
        imported_at=imported_at,
    )


@dataclass
class ValidationInfo:
    """Validation status for CMF/PSO objects."""
    schema: str
    status: str
    errors: List[str]


# ------------------------------------------------------------
# PSO â€” Prismata Schematic Object
# ------------------------------------------------------------

@dataclass
class PSO:
    """
    Canonical runtime representation of a CMF object.

    All fields mirror the CMF envelope.
    The `content` field is schemaâ€‘agnostic and may evolve freely.
    """

    id: str
    udi: str
    kind: str
    version: str
    tenant: Optional[str]

    source: SourceInfo
    metadata: MetadataInfo
    content: Dict
    relations: RelationsInfo
    validation: ValidationInfo
    notes: List[str]


# ------------------------------------------------------------
# CMF â†’ PSO Constructor
# ------------------------------------------------------------

def pso_from_cmf(cmf: Dict) -> PSO:
    """
    Convert a validated CMF capsule into a PSO runtime object.

    Assumes:
    - cmf_envelope_validator has run
    - udi_validator has run
    - canonical_schema_validator has run (if kind == schema)
    - relations_validator has run

    This function performs no validation itself.
    It is a pure, deterministic CMF â†’ PSO transformation.
    """

    src = cmf["source"]
    meta = cmf["metadata"]
    rel = cmf["relations"]
    val = cmf["validation"]

    return PSO(
        id=cmf["id"],
        udi=cmf["udi"],
        kind=cmf["kind"],
        version=cmf["version"],
        tenant=cmf["tenant"],

        source=source_info(src),

        metadata=MetadataInfo(
            name=meta["name"],
            description=meta.get("description"),
            tags=meta.get("tags", []),
        ),

        content=cmf["content"],

        relations=RelationsInfo(
            depends_on=relation_udis(rel["depends_on"]),
            provides=relation_udis(rel["provides"]),
            conflicts_with=relation_udis(rel["conflicts_with"]),
        ),

        validation=ValidationInfo(
            schema=reference_udi(val["schema"]),
            status=val["status"],
            errors=val.get("errors", []),
        ),

        notes=cmf["notes"],
    )

