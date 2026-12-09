import os
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))


TEST_ROOT = Path(__file__).resolve().parent
CANONICAL_SCHEMA_FIXTURES = {
    "valid_schema_cmf.yaml",
    "invalid_schema_missing_fields.yaml",
}
INTENTIONALLY_INVALID_FIXTURES = {
    "invalid_udi.yaml",
}
CANONICAL_SCHEMA_TEST_UDIS = {
    "prismata.core.schema.schema",
}
CANDIDATE_SCANNER_TEST_MODULES = {
    "test_udi_candidate_scanner.py",
}
UDI_PATTERN = re.compile(r"^[a-z][a-z0-9-]*\.[a-z][a-z0-9-]*\.([a-z0-9-]+)\.[a-z0-9-]+$")
UDI_LITERAL_PATTERN = re.compile(r"\b[a-z][a-z0-9-]*\.[a-z][a-z0-9-]*\.[a-z0-9-]+\.[a-z0-9-]+\b")


def test_fixture_udis_use_test_kind_prefix():
    fixtures = TEST_ROOT / "fixtures"
    failures = []

    for path in sorted(fixtures.glob("*.yaml")):
        if path.name in CANONICAL_SCHEMA_FIXTURES:
            continue
        if path.name in INTENTIONALLY_INVALID_FIXTURES:
            continue

        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        udi = data.get("udi") if isinstance(data, dict) else None
        if not isinstance(udi, str):
            failures.append(f"{path.name}: missing/string UDI")
            continue

        match = UDI_PATTERN.match(udi)
        if not match:
            failures.append(f"{path.name}: invalid four-segment UDI '{udi}'")
            continue

        kind = match.group(1)
        if not kind.startswith("test-"):
            failures.append(f"{path.name}: UDI kind '{kind}' does not start with 'test-'")

    assert not failures, "\n".join(failures)


def test_test_modules_only_use_test_kind_udis():
    failures = []

    for path in sorted(TEST_ROOT.glob("test_*.py")):
        if path.name in CANDIDATE_SCANNER_TEST_MODULES:
            continue
        text = path.read_text(encoding="utf-8")
        for udi in sorted(set(UDI_LITERAL_PATTERN.findall(text))):
            if udi in CANONICAL_SCHEMA_TEST_UDIS:
                continue

            match = UDI_PATTERN.match(udi)
            if not match:
                continue

            kind = match.group(1)
            if not kind.startswith("test-"):
                failures.append(f"{path.name}: UDI '{udi}' kind '{kind}' does not start with 'test-'")

    assert not failures, "\n".join(failures)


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
