__all__: list[str] = []


def __getattr__(name: str):
    if name in {
        "UdiCandidateRecord",
        "scan_udi_candidates",
        "scan_and_write_udi_candidates",
        "write_candidate_csv",
        "write_candidate_markdown",
        "format_source_path",
    }:
        from .validators import udi_candidate_scanner as module

        return getattr(module, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name}")