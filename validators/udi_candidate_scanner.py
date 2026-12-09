#!/usr/bin/env python3
"""
Externally available scanner for four-segment UDI candidates.

This scanner searches Markdown, JSON, and YAML text recursively and does not
depend on YAML/JSON parsing. It reports regex candidates found anywhere in the
source text.
"""

from __future__ import annotations

import argparse
import csv
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Sequence


SUPPORTED_EXTENSIONS = {".md", ".json", ".yaml", ".yml"}

UDI_CANDIDATE_PATTERN = re.compile(
    r"(?<![A-Za-z0-9_.-])"
    r"[a-z][a-z0-9-]*"
    r"\.[a-z][a-z0-9-]*"
    r"\.[a-z][a-z0-9-]*"
    r"\.[a-z][a-z0-9-]+"
    r"(?![A-Za-z0-9_.-])"
)

LIKELY_FIELD_PATTERN = re.compile(
    r"(?i)\b(?:udi|ref_udi|udi_ref_set|imports?|depends_on|provides|conflicts_with|schema|validation)\b\s*[:=]"
)


@dataclass(frozen=True)
class UdiCandidateRecord:
    path: str
    source_file_type: str
    line_number: int
    candidate_regex_match: str
    parent_field: str

    def to_table_row(self) -> dict[str, str]:
        return {
            "PATH": self.path,
            "SOURCE_FILE_TYPE": self.source_file_type,
            "LINE": str(self.line_number),
            "CANDIDATE_REGEX_MATCH": self.candidate_regex_match,
            "PARENT_FIELD": self.parent_field,
        }


def iter_candidate_files(folder: Path) -> Iterable[Path]:
    for path in sorted(folder.rglob("*")):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            yield path


def format_source_path(
    source_path: str | Path,
    scan_folder: str | Path,
    *,
    full_path: bool = False,
    max_parents: int = 3,
) -> str:
    """Format a source path for reports; full_path overrides max_parents."""
    if max_parents < 0:
        raise ValueError("max_parents must be zero or greater")

    resolved_source = Path(source_path).resolve()
    if full_path:
        return str(resolved_source)

    resolved_folder = Path(scan_folder).resolve()
    try:
        relative = resolved_source.relative_to(resolved_folder)
    except ValueError:
        relative = resolved_source

    parts = relative.parts
    if len(parts) <= 1:
        return str(relative)

    parents = list(parts[:-1])
    filename = parts[-1]
    if len(parents) <= max_parents:
        return str(relative)

    if max_parents == 0:
        return str(Path("...", filename))

    return str(Path("...", *parents[-max_parents:], filename))


def find_yaml_parent_field(lines: Sequence[str], line_index: int) -> str:
    line = lines[line_index]
    same_line_key = re.match(r"^\s*(?:-\s*)?([A-Za-z][A-Za-z0-9_-]*)\s*:+", line)
    if same_line_key:
        return same_line_key.group(1)

    indent = len(line) - len(line.lstrip(" "))
    stack: List[tuple[int, str]] = []
    key_pattern = re.compile(r"^\s*(?:-\s*)?([A-Za-z][A-Za-z0-9_-]*)\s*:")

    for earlier in lines[: line_index + 1]:
        if not earlier.strip() or earlier.lstrip().startswith("#"):
            continue
        current_indent = len(earlier) - len(earlier.lstrip(" "))
        match = key_pattern.match(earlier)
        if not match:
            continue
        while stack and stack[-1][0] >= current_indent:
            stack.pop()
        stack.append((current_indent, match.group(1)))

    if stack:
        return stack[-1][1]
    return ""


def find_json_parent_field(
    lines: Sequence[str], line_index: int, candidate_start: int
) -> str:
    line = lines[line_index]
    key_pattern = re.compile(r'["\']([A-Za-z][A-Za-z0-9_-]*)["\']\s*:')
    before_candidate = line[:candidate_start]
    matches = list(key_pattern.finditer(before_candidate))
    if matches:
        return matches[-1].group(1)
    return ""


def find_parent_field(
    source_file_type: str,
    text: str,
    line_number: int,
    candidate_start: int = 0,
) -> str:
    lines = text.splitlines()
    line_index = line_number - 1
    if line_index < 0 or line_index >= len(lines):
        return ""
    if source_file_type in {"yaml", "yml"}:
        return find_yaml_parent_field(lines, line_index)
    if source_file_type == "json":
        return find_json_parent_field(lines, line_index, candidate_start)
    return ""


def scan_udi_candidates(folder: str | Path) -> List[UdiCandidateRecord]:
    """
    Recursively scan a folder for strict four-segment UDI candidates.

    The scan is text-based and includes Markdown, JSON, and YAML files.
    Each regex match is returned with its source path and 1-based line number.
    """
    folder_path = Path(folder).resolve()
    if not folder_path.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder_path}")
    if not folder_path.is_dir():
        raise NotADirectoryError(f"Expected a folder: {folder_path}")

    records: List[UdiCandidateRecord] = []
    for path in iter_candidate_files(folder_path):
        text = path.read_text(encoding="utf-8")
        for line_number, line in enumerate(text.splitlines(), start=1):
            for match in UDI_CANDIDATE_PATTERN.finditer(line):
                line_prefix = line[: match.end()]
                parent_field = find_parent_field(
                    path.suffix.lower().lstrip("."),
                    text,
                    line_number,
                    match.start(),
                )
                records.append(
                    UdiCandidateRecord(
                        path=str(path.resolve()),
                        source_file_type=path.suffix.lower().lstrip("."),
                        line_number=line_number,
                        candidate_regex_match=line_prefix,

                        parent_field=parent_field,
                    )
                )
    return records


def render_markdown_table(
    records: Sequence[UdiCandidateRecord],
    *,
    scan_folder: str | Path = ".",
    full_path: bool = False,
    max_parents: int = 3,
) -> str:
    headers = [
        "PATH",
        "SOURCE_FILE_TYPE",
        "LINE",
        "CANDIDATE_REGEX_MATCH",
        "PARENT_FIELD",
    ]
    if not records:
        body = "| - | - | - | - | - |"
    else:
        body_lines = []
        for record in records:
            row = record.to_table_row()
            row["PATH"] = format_source_path(
                record.path,
                scan_folder,
                full_path=full_path,
                max_parents=max_parents,
            )
            body_lines.append(
                "| "
                + " | ".join(
                    str(row[header]).replace("|", "\\|").replace("\n", " ")
                    for header in headers
                )
                + " |"
            )
        body = "\n".join(body_lines)

    return (
        "| " + " | ".join(headers) + " |\n"
        "|---|---|---|---|---|\n"
        + body
    )


def write_candidate_csv(
    records: Sequence[UdiCandidateRecord],
    output_path: str | Path,
    *,
    scan_folder: str | Path = ".",
    full_path: bool = False,
    max_parents: int = 3,
) -> Path:
    path = Path(output_path).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    headers = [
        "PATH",
        "SOURCE_FILE_TYPE",
        "LINE",
        "CANDIDATE_REGEX_MATCH",
        "PARENT_FIELD",
    ]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers)
        writer.writeheader()
        for record in records:
            row = record.to_table_row()
            row["PATH"] = format_source_path(
                record.path,
                scan_folder,
                full_path=full_path,
                max_parents=max_parents,
            )
            writer.writerow(row)
    return path


def write_candidate_markdown(
    records: Sequence[UdiCandidateRecord],
    output_path: str | Path,
    *,
    scan_folder: str | Path = ".",
    full_path: bool = False,
    max_parents: int = 3,
) -> Path:
    path = Path(output_path).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        render_markdown_table(
            records,
            scan_folder=scan_folder,
            full_path=full_path,
            max_parents=max_parents,
        )
        + "\n",
        encoding="utf-8",
    )
    return path


def scan_and_write_udi_candidates(
    folder: str | Path,
    csv_output_path: str | Path,
    markdown_output_path: str | Path,
    *,
    full_path: bool = False,
    max_parents: int = 3,
) -> tuple[List[UdiCandidateRecord], Path, Path]:
    """Public convenience API: scan recursively and always write CSV and Markdown."""
    if max_parents < 0:
        raise ValueError("max_parents must be zero or greater")
    records = scan_udi_candidates(folder)
    csv_path = write_candidate_csv(
        records,
        csv_output_path,
        scan_folder=folder,
        full_path=full_path,
        max_parents=max_parents,
    )
    markdown_path = write_candidate_markdown(
        records,
        markdown_output_path,
        scan_folder=folder,
        full_path=full_path,
        max_parents=max_parents,
    )
    return records, csv_path, markdown_path


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Recursively scan MD, JSON, and YAML files for four-segment UDI candidates."
    )
    parser.add_argument("folder", help="Single folder to scan recursively")
    parser.add_argument(
        "--csv-output",
        default="udi-candidates.csv",
        help="CSV report path (default: udi-candidates.csv)",
    )
    parser.add_argument(
        "--markdown-output",
        default="udi-candidates.md",
        help="Markdown report path (default: udi-candidates.md)",
    )
    parser.add_argument(
        "--full-path",
        action="store_true",
        help="Print full absolute source paths; overrides --max-parents",
    )
    parser.add_argument(
        "--max-parents",
        type=int,
        default=3,
        help="Maximum parent directories to display (default: 3)",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)
    if args.max_parents < 0:
        parser.error("--max-parents must be zero or greater")
        return 2
    try:
        records, csv_path, markdown_path = scan_and_write_udi_candidates(
            args.folder,
            args.csv_output,
            args.markdown_output,
            full_path=args.full_path,
            max_parents=args.max_parents,
        )
    except (FileNotFoundError, NotADirectoryError) as exc:
        parser.error(str(exc))
        return 2

    print(
        render_markdown_table(
            records,
            scan_folder=args.folder,
            full_path=args.full_path,
            max_parents=args.max_parents,
        )
    )
    print(f"\nCSV: {csv_path}")
    print(f"Markdown: {markdown_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
