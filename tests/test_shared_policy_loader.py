import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from PrismataCore.validators.shared_policy_loader import (
    load_shared_policy_bundle,
    select_runtime_policy,
)


def test_load_shared_policy_bundle():
    bundle = load_shared_policy_bundle()
    assert "contract" in bundle
    assert "modes" in bundle
    assert "overlays" in bundle

    assert "strict" in bundle["modes"]
    assert "advisory" in bundle["modes"]

    expected_overlays = {
        "alexandria",
        "seshat",
        "prismatacore",
        "prismatasdk",
        "prismatacorp",
        "sia",
    }
    assert expected_overlays.issubset(set(bundle["overlays"].keys()))


def test_select_runtime_policy():
    bundle = load_shared_policy_bundle()
    selected = select_runtime_policy(bundle, repository="PrismataCore", mode="strict")

    assert selected["mode"]["mode"] == "strict"
    assert selected["overlay"]["repository"] == "PrismataCore"
    assert "rule_set" in selected["contract"]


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
