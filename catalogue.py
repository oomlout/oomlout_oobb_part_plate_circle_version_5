"""Materialized production records for the circular plate printer projects."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent


def config(root=ROOT):
    return dict(title="OOBB circular plates", summary="Round OOBB mounting plates.",
                native_primary=True, report_incompatible_p1s_parts=True)


def records(root=ROOT):
    for source in sorted((root / "parts_source").glob("*/working.yaml")):
        folder = root / "parts" / source.parent.name
        data = yaml.safe_load((folder / "working.yaml").read_bytes())
        yield folder, dict(data, id=folder.name)
