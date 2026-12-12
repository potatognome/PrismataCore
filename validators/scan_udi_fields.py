#!/usr/bin/env python3
"""
Scan files/folders for UDI field values and report compliance results.

Supported file types:
- YAML (.yaml/.yml)
- JSON (.json)
- Markdown (.md) via YAML metadata blocks delimited by --- ... ---
"""

from __future__ import annotations

import argparse
import csv
import fnmatch
import json
import logging
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

import yaml


LOGGER = logging.getLogger("udi-scan")

NONCONFORMANCE_INVALID_SEGMENT_COUNT = "INVALID_UDI_SEGMENT_COUNT"
NONCONFORMANCE_NON_UNIQUE = "NON_UNIQUE_UDI_FIELD_VALUE"

SEVERITY_MINOR = "MINOR"
SEVERITY_CRITICAL = "CRITICAL"

VALIDITY_NONCONFORMANCES = {NONCONFORMANCE_INVALID_SEGMENT_COUNT}
UNIQUENESS_NONCONFORMANCES = {NONCONFORMANCE_NON_UNIQUE}

SUPPORTED_EXTENSIONS = {".yaml", ".yml", ".json", ".md"}
UDI_FIELD_NAMES = {"udi", "ref_udi", "udi_ref_set"}
REFERENCE_FIELD_NAMES = {"ref_udi", "udi_ref_set"}


@dataclass
class UdiRecord:
    udi: str
    file_path: str
    field_path: str
    field_name: str
    line_number: int = 0
    column_number: int = 0
    non_conformances: List[str] = field(default_factory=list)

    def is_valid(self) -> bool:
        return all(code not in VALIDITY_NONCONFORMANCES for code in self.non_conformances)

    def is_unique(self) -> bool:
        return all(code not in UNIQUENESS_NONCONFORMANCES for code in self.non_conformances)

    def to_table_row(self) -> Dict[str, str]:
        return {
            "UDI": self.udi,
            "FILE_PATH": self.file_path,
            "LINE": str(self.line_number) if self.line_number else "",
            "COLUMN": str(self.column_number) if self.column_number else "",
            "IS_UNIQUE": str(self.is_unique()).upper(),
            "IS_VALID": str(self.is_valid()).upper(),
            "NON_CONFORMANCES": "; ".join(sorted(set(self.non_conformances))) or "NONE",
        }


@dataclass
class ScanContext:
    udi_counts: Dict[str, int]


class NonConformanceHandler:
    code: str = ""
    severity: str = ""

    def evaluate(self, record: UdiRecord, context: ScanContext) -> bool:
        raise NotImplementedError


class InvalidUdiSegmentCountHandler(NonConformanceHandler):
    code = NONCONFORMANCE_INVALID_SEGMENT_COUNT
    severity = SEVERITY_MINOR

    def evaluate(self, record: UdiRecord, context: ScanContext) -> bool:
        return record.udi.count(".") != 3


class NonUniqueUdiHandler(NonConformanceHandler):
    code = NONCONFORMANCE_NON_UNIQUE
    severity = SEVERITY_CRITICAL

    def evaluate(self, record: UdiRecord, context: ScanContext) -> bool:
        if record.field_name in REFERENCE_FIELD_NAMES:
            return False
        return context.udi_counts.get(record.udi, 0) > 1


HANDLERS: Sequence[NonConformanceHandler] = (
    InvalidUdiSegmentCountHandler(),
    NonUniqueUdiHandler(),
)


def normalize_field_name(name: str) -> str:
    return name.strip().lower().rstrip(":")


def is_udi_field_name(name: str) -> bool:
    return normalize_field_name(name) in UDI_FIELD_NAMES


def parse_outputs(value: str) -> Set[str]:
    outputs = {part.strip().lower() for part in value.split(",") if part.strip()}
    supported = {"terminal", "log", "markdown", "csv"}
    unknown = outputs - supported
    if unknown:
        raise ValueError(f"Unknown output targets: {sorted(unknown)}")
    return outputs or {"terminal"}


def parse_file(path: Path) -> List[Tuple[str, str, str]]:
    ext = path.suffix.lower()
    if ext not in SUPPORTED_EXTENSIONS:
        return []

    text = path.read_text(encoding="utf-8")
    if ext in {".yaml", ".yml"}:
        return parse_yaml_text(text, "$")
    if ext == ".json":
        return parse_json_text(text)
    if ext == ".md":
        return parse_markdown_text(text)
    return []


def parse_yaml_text(text: str, root_prefix: str) -> List[Tuple[str, str, str]]:
    values: List[Tuple[str, str, str]] = []
    try:
        docs = list(yaml.safe_load_all(text))
    except Exception as exc:
        raise ValueError(f"YAML parse error: {exc}")

    for idx, doc in enumerate(docs):
        if doc is None:
            continue
        prefix = f"{root_prefix}.doc[{idx}]"
        values.extend(find_udi_fields(doc, prefix))
    return values


def parse_json_text(text: str) -> List[Tuple[str, str, str]]:
    try:
        obj = json.loads(text)
    except Exception as exc:
        raise ValueError(f"JSON parse error: {exc}")
    return find_udi_fields(obj, "$.doc[0]")


def parse_markdown_text(text: str) -> List[Tuple[str, str, str]]:
    lines = text.splitlines()
    values: List[Tuple[str, str, str]] = []
    block_ranges: List[Tuple[int, int]] = []
    block_index = 0
    i = 0

    while i < len(lines):
        if lines[i].strip() != "---":
            i += 1
            continue
        j = i + 1
        while j < len(lines) and lines[j].strip() != "---":
            j += 1
        if j >= len(lines):
            break
        block_text = "\n".join(lines[i + 1 : j])
        block_ranges.append((i, j))
        try:
            parsed = yaml.safe_load(block_text)
            if isinstance(parsed, (dict, list)):
                prefix = f"$.mdblock[{block_index}]"
                values.extend(find_udi_fields(parsed, prefix))
                block_index += 1
        except Exception:
            pass
        i = j + 1

    values.extend(parse_markdown_line_level_udi(lines, block_ranges))
    return values


def parse_markdown_line_level_udi(
    lines: Sequence[str], block_ranges: Sequence[Tuple[int, int]]
) -> List[Tuple[str, str, str]]:
    pattern = re.compile(
        r"^\s*(udi|ref_udi|udi_ref_set)\s*:+\s*([^\s#]+)\s*$",
        re.IGNORECASE,
    )
    values: List[Tuple[str, str, str]] = []

    for line_no, line in enumerate(lines, start=1):
        if is_inside_block(line_no - 1, block_ranges):
            continue
        match = pattern.match(line)
        if not match:
            continue
        field_name = match.group(1).lower()
        raw = match.group(2).strip().rstrip(",").strip("'\"")
        values.append((f"$.line[{line_no}].{field_name}", raw, field_name))
    return values


def is_inside_block(index: int, ranges: Sequence[Tuple[int, int]]) -> bool:
    for start, end in ranges:
        if start <= index <= end:
            return True
    return False


def find_udi_fields(node: Any, path: str) -> List[Tuple[str, str, str]]:
    values: List[Tuple[str, str, str]] = []
    if isinstance(node, dict):
        for key, value in node.items():
            next_path = f"{path}.{key}"
            if isinstance(key, str) and is_udi_field_name(key):
                field_name = normalize_field_name(key)
                if isinstance(value, str):
                    values.append((next_path, value, field_name))
                elif field_name == "udi_ref_set" and isinstance(value, list):
                    for index, item in enumerate(value):
                        if isinstance(item, str):
                            values.append(
                                (
                                    f"{next_path}[{index}]",
                                    item,
                                    field_name,
                                )
                            )
            values.extend(find_udi_fields(value, next_path))
    elif isinstance(node, list):
        for idx, item in enumerate(node):
            values.extend(find_udi_fields(item, f"{path}[{idx}]"))
    return values


def iter_target_files(target: Path, recursive: bool) -> Iterable[Path]:
    if target.is_file():
        yield target
        return
    if recursive:
        iterator = target.rglob("*")
    else:
        iterator = target.iterdir()

    for path in iterator:
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            yield path


def find_field_location(
    text: str, field_name: str, udi_value: str, search_start: int = 0
) -> Tuple[int, int, int]:
    pattern = re.compile(
        rf"(?<![A-Za-z0-9_-])[\"']?{re.escape(field_name)}[\"']?\s*:+\s*"
        rf"[\"']?{re.escape(udi_value)}[\"']?",
        re.MULTILINE,
    )
    match = pattern.search(text, search_start)
    if not match:
        return 0, 0, search_start

    value_match = re.search(re.escape(udi_value), match.group(0))
    relative_column = value_match.start() if value_match else 0
    line_number = text.count("\n", 0, match.start()) + 1
    line_start = text.rfind("\n", 0, match.start()) + 1
    column_number = match.start() - line_start + relative_column + 1
    return line_number, column_number, match.end()


def collect_records(target: Path, recursive: bool) -> List[UdiRecord]:
    records: List[UdiRecord] = []
    for path in iter_target_files(target, recursive):
        try:
            items = parse_file(path)
        except Exception as exc:
            LOGGER.warning("Skipping %s due to parse error: %s", path, exc)
            continue
        try:
            source_text = path.read_text(encoding="utf-8")
        except Exception:
            source_text = ""
        search_start = 0
        for field_path, udi_value, field_name in items:
            line_number, column_number, search_start = find_field_location(
                source_text, field_name, udi_value, search_start
            )
            records.append(
                UdiRecord(
                    udi=udi_value,
                    file_path=str(path.resolve()),
                    field_path=field_path,
                    field_name=field_name,
                    line_number=line_number,
                    column_number=column_number,
                )
            )
    return records


def apply_non_conformance_handlers(records: List[UdiRecord]) -> None:
    counts: Dict[str, int] = {}
    for record in records:
        if record.field_name == "udi":
            counts[record.udi] = counts.get(record.udi, 0) + 1
    context = ScanContext(udi_counts=counts)

    for record in records:
        for handler in HANDLERS:
            if handler.evaluate(record, context):
                record.non_conformances.append(handler.code)


def handler_severity_by_code() -> Dict[str, str]:
    return {handler.code: handler.severity for handler in HANDLERS}


def render_markdown_table(rows: Sequence[Dict[str, str]]) -> str:
    headers = [
        "UDI",
        "FILE_PATH",
        "LINE",
        "COLUMN",
        "IS_UNIQUE",
        "IS_VALID",
        "NON_CONFORMANCES",
    ]
    if not rows:
        return (
            "| UDI | FILE_PATH | LINE | COLUMN | IS_UNIQUE | IS_VALID | NON_CONFORMANCES |\n"
            "|---|---|---|---|---|---|---|\n"
            "| - | - | - | - | - | - | - |"
        )

    header_line = "| " + " | ".join(headers) + " |"
    sep_line = "|---|---|---|---|---|---|---|"
    body_lines = [
        "| "
        + " | ".join(str(row.get(header, "")).replace("\n", " ") for header in headers)
        + " |"
        for row in rows
    ]
    return "\n".join([header_line, sep_line] + body_lines)


def build_tables(
    records: Sequence[UdiRecord],
    table_mode: str,
    nonconformance_split: str,
    nonconformance_severity: Optional[Set[str]],
    nonconformance_codes: Optional[Set[str]],
) -> List[Tuple[str, List[Dict[str, str]]]]:
    full_rows = [record.to_table_row() for record in records]
    tables: List[Tuple[str, List[Dict[str, str]]]] = []

    include_all = table_mode == "all"
    if table_mode == "full" or include_all:
        tables.append(("FULL_RESULTS", full_rows))

    if table_mode == "validity" or include_all:
        valid = [r.to_table_row() for r in records if r.is_valid()]
        invalid = [r.to_table_row() for r in records if not r.is_valid()]
        tables.append(("VALID_RESULTS", valid))
        tables.append(("INVALID_RESULTS", invalid))

    if table_mode == "uniqueness" or include_all:
        unique = [r.to_table_row() for r in records if r.is_unique()]
        non_unique = [r.to_table_row() for r in records if not r.is_unique()]
        tables.append(("UNIQUE_RESULTS", unique))
        tables.append(("NON_UNIQUE_RESULTS", non_unique))

    if table_mode == "nonconformance" or include_all:
        severity_map = handler_severity_by_code()
        filtered = []
        for record in records:
            matched_codes = []
            for code in record.non_conformances:
                if nonconformance_codes and code not in nonconformance_codes:
                    continue
                if nonconformance_severity and severity_map.get(code, "") not in nonconformance_severity:
                    continue
                matched_codes.append(code)
            if matched_codes:
                clone = UdiRecord(
                    udi=record.udi,
                    file_path=record.file_path,
                    field_path=record.field_path,
                    field_name=record.field_name,
                    line_number=record.line_number,
                    column_number=record.column_number,
                    non_conformances=matched_codes,
                )
                filtered.append(clone)

        if nonconformance_split == "group":
            groups: Dict[str, List[Dict[str, str]]] = {}
            for record in filtered:
                severities = {severity_map.get(code, "UNKNOWN") for code in record.non_conformances}
                for severity in severities:
                    groups.setdefault(severity, []).append(record.to_table_row())
            for severity, rows in sorted(groups.items()):
                tables.append((f"NONCONFORMANCE_{severity}", rows))
        else:
            groups_by_code: Dict[str, List[Dict[str, str]]] = {}
            for record in filtered:
                for code in record.non_conformances:
                    groups_by_code.setdefault(code, []).append(record.to_table_row())
            for code, rows in sorted(groups_by_code.items()):
                tables.append((f"NONCONFORMANCE_{code}", rows))

    return tables


def write_markdown_report(path: Path, tables: Sequence[Tuple[str, List[Dict[str, str]]]]) -> None:
    lines: List[str] = []
    for title, rows in tables:
        lines.append(f"## {title}")
        lines.append("")
        lines.append(render_markdown_table(rows))
        lines.append("")
    path.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")


def write_csv_report(path: Path, tables: Sequence[Tuple[str, List[Dict[str, str]]]]) -> None:
    headers = [
        "TABLE",
        "UDI",
        "FILE_PATH",
        "LINE",
        "COLUMN",
        "IS_UNIQUE",
        "IS_VALID",
        "NON_CONFORMANCES",
    ]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers)
        writer.writeheader()
        for title, rows in tables:
            for row in rows:
                out = {"TABLE": title}
                out.update(row)
                writer.writerow(out)


def emit_terminal(tables: Sequence[Tuple[str, List[Dict[str, str]]]]) -> None:
    for title, rows in tables:
        print(f"\n[{title}]")
        print(render_markdown_table(rows))


def emit_log(tables: Sequence[Tuple[str, List[Dict[str, str]]]]) -> None:
    for title, rows in tables:
        LOGGER.info("[%s]\n%s", title, render_markdown_table(rows))


def parse_set_arg(value: Optional[str], normalize_upper: bool = False) -> Optional[Set[str]]:
    if not value:
        return None
    items = {item.strip() for item in value.split(",") if item.strip()}
    if normalize_upper:
        return {item.upper() for item in items}
    return items


def configure_logging(level: str, log_file: Optional[Path]) -> None:
    LOGGER.setLevel(getattr(logging, level.upper(), logging.INFO))
    LOGGER.handlers.clear()

    formatter = logging.Formatter("%(levelname)s %(message)s")
    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)
    LOGGER.addHandler(stream_handler)

    if log_file is not None:
        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setFormatter(formatter)
        LOGGER.addHandler(file_handler)


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Scan UDI field values and validate naming/uniqueness non-conformances."
    )
    parser.add_argument("target", help="File or directory to scan")
    parser.add_argument(
        "-o",
        "--recursive",
        action="store_true",
        help="Recursively scan folders",
    )
    parser.add_argument(
        "--output",
        default="terminal",
        help="Comma-separated output targets: terminal,log,markdown,csv",
    )
    parser.add_argument(
        "--table-mode",
        choices=["full", "validity", "uniqueness", "nonconformance", "all"],
        default="full",
        help="Choose the output table mode",
    )
    parser.add_argument(
        "--nonconformance-split",
        choices=["group", "type"],
        default="group",
        help="When using nonconformance tables, split by severity group or by type",
    )
    parser.add_argument(
        "--nonconformance-severity",
        default=None,
        help="Optional comma-separated severities filter (e.g. CRITICAL,MINOR)",
    )
    parser.add_argument(
        "--nonconformance-codes",
        default=None,
        help="Optional comma-separated non-conformance code filter",
    )
    parser.add_argument(
        "--markdown-path",
        default="udi_scan_report.md",
        help="Markdown report output path",
    )
    parser.add_argument(
        "--csv-path",
        default="udi_scan_report.csv",
        help="CSV report output path",
    )
    parser.add_argument(
        "--log-file",
        default=None,
        help="Log file path (required when output includes log if no default is desired)",
    )
    parser.add_argument(
        "--log-level",
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        help="Logger verbosity",
    )
    parser.add_argument(
        "--policy-root",
        default=None,
        help="Optional shared policy root (validators/shared/policies)",
    )
    parser.add_argument(
        "--repository",
        default=None,
        help="Optional repository overlay name (requires --mode)",
    )
    parser.add_argument(
        "--mode",
        default=None,
        choices=["strict", "advisory"],
        help="Optional validation mode (requires --repository)",
    )
    return parser


def _relative_scan_path(file_path: str, target: Path) -> str:
    file_abs = Path(file_path).resolve()
    if target.is_dir():
        base = target.resolve()
    else:
        base = target.resolve().parent
    try:
        relative = file_abs.relative_to(base)
    except ValueError:
        relative = file_abs
    return str(relative).replace("\\", "/")


def _path_matches_any(path_text: str, patterns: Sequence[str]) -> bool:
    return any(fnmatch.fnmatchcase(path_text, pattern) for pattern in patterns)


def _filter_records_by_runtime_policy(
    records: Sequence[UdiRecord],
    target: Path,
    overlay_content: Dict[str, Any],
    mode_content: Dict[str, Any],
) -> List[UdiRecord]:
    mode_name = str(mode_content.get("mode", "")).lower()
    enforced = overlay_content.get("enforced_paths", {})
    mode_patterns = enforced.get(mode_name, [])
    excluded_patterns = overlay_content.get("excluded_paths", [])
    if not isinstance(mode_patterns, list):
        raise ValueError(f"overlay enforced_paths.{mode_name} must be a list")
    if not isinstance(excluded_patterns, list):
        raise ValueError("overlay excluded_paths must be a list")

    kept: List[UdiRecord] = []
    for record in records:
        relative = _relative_scan_path(record.file_path, target)
        if _path_matches_any(relative, excluded_patterns):
            continue
        if mode_patterns and not _path_matches_any(relative, mode_patterns):
            continue
        kept.append(record)
    return kept


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    try:
        outputs = parse_outputs(args.output)
    except ValueError as exc:
        parser.error(str(exc))
        return 2

    target = Path(args.target).resolve()
    if not target.exists():
        parser.error(f"Target does not exist: {target}")
        return 2

    log_file = Path(args.log_file).resolve() if args.log_file else None
    if "log" in outputs and log_file is None:
        log_file = Path("udi_scan.log").resolve()

    configure_logging(args.log_level, log_file)
    LOGGER.info("Starting UDI scan for target: %s", target)

    records = collect_records(target, args.recursive)
    apply_non_conformance_handlers(records)

    selected_policy: Optional[Dict[str, Any]] = None
    if args.repository or args.mode or args.policy_root:
        if not args.repository or not args.mode:
            parser.error("--repository and --mode are required when using policy selection")
            return 2
        if __package__:
            from .shared_policy_loader import load_shared_policy_bundle, select_runtime_policy
        else:
            import os
            import sys

            sys.path.insert(
                0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
            )
            from PrismataCore.validators.shared_policy_loader import (
                load_shared_policy_bundle,
                select_runtime_policy,
            )

        policy_root = (
            Path(args.policy_root).resolve()
            if args.policy_root
            else Path(__file__).resolve().parent / "shared" / "policies"
        )
        bundle = load_shared_policy_bundle(policy_root)
        selected_policy = select_runtime_policy(bundle, args.repository, args.mode)
        records = _filter_records_by_runtime_policy(
            records=records,
            target=target,
            overlay_content=selected_policy["overlay"],
            mode_content=selected_policy["mode"],
        )
        LOGGER.info(
            "Applied policy selection: repository=%s, mode=%s, records_in_scope=%d",
            args.repository,
            args.mode,
            len(records),
        )

    severity_filter = parse_set_arg(args.nonconformance_severity, normalize_upper=True)
    code_filter = parse_set_arg(args.nonconformance_codes, normalize_upper=False)
    tables = build_tables(
        records=records,
        table_mode=args.table_mode,
        nonconformance_split=args.nonconformance_split,
        nonconformance_severity=severity_filter,
        nonconformance_codes=code_filter,
    )

    if "terminal" in outputs:
        emit_terminal(tables)
    if "log" in outputs:
        emit_log(tables)
    if "markdown" in outputs:
        markdown_path = Path(args.markdown_path).resolve()
        write_markdown_report(markdown_path, tables)
        LOGGER.info("Wrote markdown report: %s", markdown_path)
    if "csv" in outputs:
        csv_path = Path(args.csv_path).resolve()
        write_csv_report(csv_path, tables)
        LOGGER.info("Wrote CSV report: %s", csv_path)

    critical_count = 0
    minor_count = 0
    severity_map = handler_severity_by_code()
    for record in records:
        for code in set(record.non_conformances):
            if severity_map.get(code) == SEVERITY_CRITICAL:
                critical_count += 1
            elif severity_map.get(code) == SEVERITY_MINOR:
                minor_count += 1

    LOGGER.info(
        "Completed scan: records=%d, critical_nonconformances=%d, minor_nonconformances=%d",
        len(records),
        critical_count,
        minor_count,
    )

    if selected_policy and selected_policy["mode"].get("mode", "").lower() == "strict":
        if critical_count > 0 or minor_count > 0:
            return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
