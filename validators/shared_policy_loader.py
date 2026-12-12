#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Dict, Any

import yaml

if __package__:
    from .cmf_envelope_validator import validate_cmf_envelope
    from .udi_validator import validate_udi
else:
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
    from PrismataCore.validators.cmf_envelope_validator import validate_cmf_envelope
    from PrismataCore.validators.udi_validator import validate_udi


DEFAULT_POLICY_ROOT = Path(__file__).resolve().parent / "shared" / "policies"
EXPECTED_KIND = "validator-profile"


def load_policy_document(path: Path) -> Dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path} does not contain a CMF object")

    validate_cmf_envelope(data)
    validate_udi(data, repo_scope="core")

    if data["kind"] != EXPECTED_KIND:
        raise ValueError(f"{path} kind must be '{EXPECTED_KIND}'")

    content = data.get("content")
    if not isinstance(content, dict):
        raise ValueError(f"{path} content must be an object")

    return data


def _load_profile_contract(policy_root: Path) -> Dict[str, Any]:
    path = policy_root / "profile.contract.yaml"
    cmf = load_policy_document(path)
    required_keys = {"profile_version", "default_severity", "rule_set", "path_classes"}
    content = cmf["content"]
    missing = sorted(k for k in required_keys if k not in content)
    if missing:
        raise ValueError(f"{path} content missing keys: {missing}")
    return cmf


def _load_mode_profiles(policy_root: Path) -> Dict[str, Dict[str, Any]]:
    modes_dir = policy_root / "modes"
    modes: Dict[str, Dict[str, Any]] = {}
    for path in sorted(modes_dir.glob("*.yaml")):
        cmf = load_policy_document(path)
        content = cmf["content"]
        mode = content.get("mode")
        if not isinstance(mode, str) or not mode:
            raise ValueError(f"{path} content.mode must be a non-empty string")
        if mode in modes:
            raise ValueError(f"duplicate mode profile '{mode}'")
        modes[mode] = cmf
    if not modes:
        raise ValueError(f"no mode profiles found in {modes_dir}")
    return modes


def _load_overlay_profiles(policy_root: Path) -> Dict[str, Dict[str, Any]]:
    overlays_dir = policy_root / "overlays"
    overlays: Dict[str, Dict[str, Any]] = {}
    for path in sorted(overlays_dir.glob("*.yaml")):
        cmf = load_policy_document(path)
        content = cmf["content"]
        repository = content.get("repository")
        if not isinstance(repository, str) or not repository:
            raise ValueError(f"{path} content.repository must be a non-empty string")
        key = repository.lower()
        if key in overlays:
            raise ValueError(f"duplicate overlay profile for repository '{repository}'")
        overlays[key] = cmf
    if not overlays:
        raise ValueError(f"no overlay profiles found in {overlays_dir}")
    return overlays


def load_shared_policy_bundle(policy_root: Path = DEFAULT_POLICY_ROOT) -> Dict[str, Any]:
    return {
        "contract": _load_profile_contract(policy_root),
        "modes": _load_mode_profiles(policy_root),
        "overlays": _load_overlay_profiles(policy_root),
    }


def select_runtime_policy(bundle: Dict[str, Any], repository: str, mode: str) -> Dict[str, Any]:
    mode_key = mode.lower()
    repo_key = repository.lower()

    if mode_key not in bundle["modes"]:
        raise ValueError(f"unknown mode '{mode}'")
    if repo_key not in bundle["overlays"]:
        raise ValueError(f"unknown repository overlay '{repository}'")

    return {
        "contract": bundle["contract"]["content"],
        "mode": bundle["modes"][mode_key]["content"],
        "overlay": bundle["overlays"][repo_key]["content"],
    }


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Load shared validator policy bundle and optional runtime selection."
    )
    parser.add_argument(
        "--policy-root",
        default=str(DEFAULT_POLICY_ROOT),
        help="Path to validators/shared/policies",
    )
    parser.add_argument("--repository", help="Repository overlay name (e.g. PrismataCore)")
    parser.add_argument("--mode", help="Mode name (e.g. strict, advisory)")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)
    policy_root = Path(args.policy_root).resolve()
    bundle = load_shared_policy_bundle(policy_root)

    if args.repository or args.mode:
        if not args.repository or not args.mode:
            parser.error("--repository and --mode must be provided together")
            return 2
        selected = select_runtime_policy(bundle, args.repository, args.mode)
        print(json.dumps(selected, indent=2))
        return 0

    summary = {
        "contract_udi": bundle["contract"]["udi"],
        "mode_profiles": sorted(bundle["modes"].keys()),
        "overlay_profiles": sorted(bundle["overlays"].keys()),
    }
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
