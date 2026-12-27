from collections import Counter
import csv
from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


class ExportGuideTests(unittest.TestCase):
    def test_native_links(self):
        records = sorted((ROOT / "config/part_details").glob("*/working.yaml"))
        self.assertTrue(records)
        for record in records:
            ident = record.parent.name
            folder = ROOT / "parts" / ident
            with self.subTest(design=ident):
                human = (folder / "README.md").read_text(encoding="utf-8").split("<!-- workshop:end -->")[0]
                notes = (folder / "README_AI.md").read_text(encoding="utf-8").split("<!-- workshop:end -->")[0]
                self.assertIn(f"--filter {ident} --no-actions --slice", notes)
                self.assertIn(f'folder = Path("parts") / "{ident}"', notes)
                for file in ("true.step", "3dpr_solidcraft.stl", "3dpr_solidcraft_measurements.json"):
                    self.assertTrue((folder / file).is_file())
                    self.assertIn(f"]({file})", notes)
                self.assertIn("](true.step)", human)
                self.assertIn("](3dpr_solidcraft.stl)", human)
                details = yaml.safe_load(record.read_bytes())
                rows = list(csv.DictReader((folder / "holes.csv").read_text(encoding="utf-8").splitlines()))
                counts = Counter(row["size"] for row in rows)
                for size in ("M6", "M3"):
                    self.assertIn(f"{counts[size]} {size} positions", human)
                grid = details["fabrication"]
                diameter = details["width"] * grid["grid_mm"] - grid["edge_allowance_mm"]
                self.assertIn(f'{diameter:g} × {details["depth"]} mm', human)
                self.assertIn("](holes.csv)", human)
                self.assertIn("](laser_flat.dxf)", human)
