from dataclasses import dataclass
from typing import Optional, List

@dataclass
class SourceInfo:
    path: str
    repo: str
    imported_at: str

@dataclass
class MetadataInfo:
    name: str
    description: Optional[str]
    tags: List[str]

@dataclass
class RelationsInfo:
    depends_on: List[str]
    provides: List[str]
    conflicts_with: List[str]

@dataclass
class ValidationInfo:
    schema: str
    status: str
    errors: List[str]

@dataclass
class PSO:
    id: str
    udi: str
    kind: str
    version: str
    tenant: Optional[str]
    source: SourceInfo
    metadata: MetadataInfo
    content: dict
    relations: RelationsInfo
    validation: ValidationInfo
    notes: List[str]


def relation_udis(value) -> List[str]:
    if isinstance(value, list):
        return value
    if isinstance(value, dict) and set(value) == {"udi_ref_set"}:
        udis = value["udi_ref_set"]
        if isinstance(udis, list):
            return udis
    raise ValueError(
        "Relation value must be a list or object containing udi_ref_set"
    )


def reference_udi(value) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, dict) and set(value) == {"udi_ref_set"}:
        udis = value["udi_ref_set"]
        if isinstance(udis, list) and len(udis) == 1 and isinstance(udis[0], str):
            return udis[0]
    raise ValueError("Reference must be a string or a single-item udi_ref_set")


def source_info(src: dict) -> SourceInfo:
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


def pso_from_cmf(cmf: dict) -> PSO:
    # assume cmf_envelope_validator + udi_validator already run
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
