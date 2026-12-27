"""Check circle selection, publication stages and hole maps."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import yaml

import action_make_all
import working
from working_populate import ROOT, definition, definitions
from working_hole_map import positions, diagram


class CircleRecordTests(unittest.TestCase):
    def test_unique_positions_and_print_allowances(self):
        expected = {3:(5,8), 5:(13,36), 7:(29,92), 9:(57,164), 11:(89,244), 13:(121,352), 15:(161,472)}
        for part in definitions():
            key = "_".join(part[f"taxonomy_{i}"] for i in range(1,8))
            holes = positions(ROOT/"parts"/key)
            self.assertEqual(len(holes), len({(h["x_mm"],h["y_mm"]) for h in holes}))
            self.assertEqual(tuple(sum(h["size"] == size for h in holes) for size in ("M6","M3")),
                             expected[part["width"]])
            self.assertEqual({(h["nominal_mm"],h["print_mm"]) for h in holes}, {(6,6.5),(3,3.6)})
            self.assertEqual(diagram(part,holes).count('stroke="#9b3641"'), 8 if part["width"] == 7 else 0)

    def test_mismatched_source(self):
        with self.assertRaises(ValueError):
            definitions(filter="no_such_size")
        original = next((ROOT/"config/part_details").glob("*_7_width_7_height_3_depth/working.yaml"))
        row = yaml.safe_load(original.read_bytes())
        pieces = []
        pieces.append(dict(row["printed_pieces"][0],quantity=2))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/original.parent.name/"working.yaml"
            path.parent.mkdir()
            for key,value in (("height",5),("depth",4),("depth",True),("item_specific","basic"),
                              ("run_scad","false"),("printed_pieces",pieces),("taxonomy_5","9_width")):
                with self.subTest(key=key, value=value):
                    path.write_text(yaml.safe_dump(dict(row, **{key:value})),encoding="utf-8")
                    with self.assertRaises(ValueError):
                        definition(path)

    def test_cached_build_keeps_native_and_desktop_stages_off(self):
        with patch.object(working,"run") as run:
            action_make_all.main(reuse_cad=True, filter="7_width", slice_profiles=True)
        settings = run.call_args.kwargs
        for key in ("run_solidcraft","run_scad","run_action","run_svg","run_presentation"):
            self.assertFalse(settings[key])
        for key in ("run_oomp_populate","run_oomp","run_publication","run_3mf","slice_profiles"):
            self.assertTrue(settings[key])
        self.assertEqual(settings["filter"], "7_width")

    def test_documentation_entry_point(self):
        import action_generate_readmes
        with patch("working_navigation.generate_navigation") as publish:
            action_generate_readmes.main(filter="5_width")
            publish.assert_called_once_with(ROOT/"parts",selected="5_width")
