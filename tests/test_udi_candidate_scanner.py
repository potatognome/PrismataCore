import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from PrismataCore.validators.udi_candidate_scanner import (
    format_source_path,
    scan_and_write_udi_candidates,
    scan_udi_candidates,
)


def test_candidate_scanner_is_recursive_and_writes_both_reports():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        nested = root / "nested"
        nested.mkdir()

        (nested / "sample.md").write_text(
            "udi: prismata.core.test-schema.sample\n"
            "Text reference prismata.kad.reference.glossary and invalid prismata.one.two\n",
            encoding="utf-8",
        )
        (root / "ignored.txt").write_text(
            "prismata.core.test-schema.ignored\n",
            encoding="utf-8",
        )

        records = scan_udi_candidates(root)
        assert len(records) == 2
        assert records[0].candidate_regex_match == "udi: prismata.core.test-schema.sample"
        assert records[0].parent_field == ""
        assert records[0].source_file_type == "md"

        csv_path = root / "report.csv"
        markdown_path = root / "report.md"
        returned_records, written_csv, written_markdown = scan_and_write_udi_candidates(
            root,
            csv_path,
            markdown_path,
        )

        assert len(returned_records) == 2
        assert written_csv.exists()
        assert written_markdown.exists()
        assert "CANDIDATE_REGEX_MATCH" in csv_path.read_text(encoding="utf-8")
        assert "SOURCE_FILE_TYPE" in csv_path.read_text(encoding="utf-8")
        assert "PARENT_FIELD" in markdown_path.read_text(encoding="utf-8")


def test_candidate_scanner_rejects_more_or_fewer_segments():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "sample.yaml").write_text(
            "valid: prismata.core.schema.valid\n"
            "too-many: prismata.core.schema.valid.extra\n",
            encoding="utf-8",
        )

        records = scan_udi_candidates(root)
        matches = [record.candidate_regex_match for record in records]
        assert matches == ["valid: prismata.core.schema.valid"]
        assert records[0].parent_field == "valid"


def test_candidate_scanner_finds_json_parent_field():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "sample.json").write_text(
            '{"relations":{"udi_ref_set":["prismata.core.schema.pane"]}}',
            encoding="utf-8",
        )

        records = scan_udi_candidates(root)
        assert len(records) == 1
        assert records[0].parent_field == "udi_ref_set"


def test_source_path_formatting_defaults_to_three_parents_and_full_overrides():
    scan_folder = Path("C:/Repository/Daniel/dev_local/PrismataCore")
    source = scan_folder / "canonical" / "kadd" / "4-implementation" / "nested" / "4-03-storage.yaml"

    default_path = format_source_path(source, scan_folder)
    assert "..." in default_path
    assert default_path.endswith("4-implementation\\nested\\4-03-storage.yaml") or default_path.endswith("4-implementation/nested/4-03-storage.yaml")

    full_path = format_source_path(
        source,
        scan_folder,
        full_path=True,
        max_parents=0,
    )
    assert full_path == str(source.resolve())


if __name__ == "__main__":
    failures = 0
    for name, obj in list(globals().items()):
        if name.startswith("test_") and callable(obj):
            try:
                obj()
                print(f"ok: {name}")
            except Exception as exc:
                failures += 1
                print(f"FAIL: {name}: {exc}")
    sys.exit(failures)
