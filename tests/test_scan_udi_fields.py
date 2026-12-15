import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from PrismataCore.validators.scan_udi_fields import (
    NONCONFORMANCE_INVALID_SEGMENT_COUNT,
    NONCONFORMANCE_NON_UNIQUE,
    apply_non_conformance_handlers,
    collect_records,
    main,
)


def test_scan_yaml_json_markdown_and_nonconformances():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)

        (root / "a.yaml").write_text(
            "\n".join(
                [
                    "id: x",
                    "udi: prismata.core.test-schema.example",
                    "kind: test-schema",
                ]
            )
            + "\n",
            encoding="utf-8",
        )

        (root / "b.json").write_text(
            '{"udi":"prismata.core.test-schema.example","nested":{"udi-ref-set":["prismata.core.test-schema.inner","prismata.core.test-schema.inner"]},"another":{"udi-ref":"prismata.core.test-schema.inner"}}',
            encoding="utf-8",
        )

        (root / "c.md").write_text(
            "\n".join(
                [
                    "# Artifact",
                    "---",
                    "udi-ref: prismata.core.test-schema.doc",
                    "---",
                    "",
                    "udi: prismata.core.test-schema.bad.extra",
                ]
            )
            + "\n",
            encoding="utf-8",
        )

        records = collect_records(root, recursive=True)
        apply_non_conformance_handlers(records)

        assert len(records) == 7

        dup_records = [r for r in records if r.udi == "prismata.core.test-schema.example"]
        assert len(dup_records) == 2
        assert all(NONCONFORMANCE_NON_UNIQUE in r.non_conformances for r in dup_records)
        assert all(r.line_number > 0 for r in dup_records)
        assert all(r.column_number > 0 for r in dup_records)

        duplicate_ref_records = [r for r in records if r.udi == "prismata.core.test-schema.inner"]
        assert len(duplicate_ref_records) == 3
        assert {r.field_name for r in duplicate_ref_records} == {"udi-ref-set", "udi-ref"}
        assert all(NONCONFORMANCE_NON_UNIQUE not in r.non_conformances for r in duplicate_ref_records)

        bad_segment = [r for r in records if r.udi == "prismata.core.test-schema.bad.extra"]
        assert len(bad_segment) == 1
        assert NONCONFORMANCE_INVALID_SEGMENT_COUNT in bad_segment[0].non_conformances


def test_scan_tolerates_ref_udi_double_colon_key():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "refs.yaml").write_text(
            "\n".join(
                [
                    "items:",
                    "  - udi-ref:: prismata.kad.test-reference.example",
                ]
            )
            + "\n",
            encoding="utf-8",
        )

        records = collect_records(root, recursive=True)
        assert len(records) == 1
        assert records[0].udi == "prismata.kad.test-reference.example"


def test_scan_schema_field_definitions_ignored():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "schema.yaml").write_text(
            "\n".join(
                [
                    "udi: prismata.core.schema.schema",
                    "kind: schema",
                    "content:",
                    "  fields:",
                    "    udi:",
                    "      type: string",
                    "      description: Canonical Prismata UDI.",
                ]
            )
            + "\n",
            encoding="utf-8",
        )

        records = collect_records(root, recursive=True)
        assert len(records) == 1
        assert records[0].field_name == "udi"
        assert records[0].udi == "prismata.core.schema.schema"


def test_scan_policy_strict_returns_nonzero_on_nonconformance():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        canonical = root / "canonical"
        canonical.mkdir(parents=True, exist_ok=True)

        payload = "\n".join(
            [
                "id: x",
                "udi: prismata.core.test-schema.example",
                "kind: test-schema",
            ]
        ) + "\n"
        (canonical / "a.yaml").write_text(payload, encoding="utf-8")
        (canonical / "b.yaml").write_text(payload, encoding="utf-8")

        policy_root = (
            Path(__file__).resolve().parents[1] / "validators" / "shared" / "policies"
        )
        rc = main(
            [
                str(root),
                "-o",
                "--output",
                "terminal",
                "--policy-root",
                str(policy_root),
                "--repository",
                "PrismataCore",
                "--mode",
                "strict",
            ]
        )
        assert rc == 1


def test_scan_policy_advisory_returns_zero_on_nonconformance():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        examples = root / "examples"
        examples.mkdir(parents=True, exist_ok=True)

        payload = "\n".join(
            [
                "id: x",
                "udi: prismata.core.test-schema.example",
                "kind: test-schema",
            ]
        ) + "\n"
        (examples / "a.yaml").write_text(payload, encoding="utf-8")
        (examples / "b.yaml").write_text(payload, encoding="utf-8")

        policy_root = (
            Path(__file__).resolve().parents[1] / "validators" / "shared" / "policies"
        )
        rc = main(
            [
                str(root),
                "-o",
                "--output",
                "terminal",
                "--policy-root",
                str(policy_root),
                "--repository",
                "PrismataSDK",
                "--mode",
                "advisory",
            ]
        )
        assert rc == 0


if __name__ == "__main__":
    failures = 0
    for name, obj in list(globals().items()):
        if name.startswith("test_") and callable(obj):
            try:
                obj()
                print(f"ok: {name}")
            except Exception as e:
                failures += 1
                print(f"FAIL: {name}: {e}")
    sys.exit(failures)
