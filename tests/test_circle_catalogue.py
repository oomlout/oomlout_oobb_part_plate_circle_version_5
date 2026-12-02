"""Guard the requested selection and the smallest circle's printable layout."""
import importlib.util
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]


class CircleCatalogueTests(unittest.TestCase):
    def test_population_contains_exactly_fourteen_circles(self):
        writer = Mock()
        with patch.dict(sys.modules, {
            "oomp_populate_helper": SimpleNamespace(build_oomp_id=lambda item: "sample", write_extras=writer),
            "working_oomp_populate_extra_detail": SimpleNamespace(main=Mock()),
        }):
            spec = importlib.util.spec_from_file_location("circle_population_test", ROOT / "working_oomp_populate.py")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            module.main()
        options = writer.call_args.args[0]
        self.assertEqual(len(options), 14)
        self.assertEqual({(p["width"], p["depth"]) for p in options},
                         {(size, depth) for size in (3, 5, 7, 9, 11, 13, 15) for depth in (3, 6)})
        for part in options:
            self.assertEqual(part["width"], part["height"])
            self.assertEqual(part["taxonomy_4"], "circle")

    def test_circle_rejects_rectangular_dimensions(self):
        import working_scad
        with self.assertRaisesRegex(ValueError, "equal width and height"):
            working_scad.get_plate({}, width=3, height=5)

    def test_bed_exclusion_uses_actual_circle_footprint(self):
        import numpy as np
        import trimesh
        from working_3mf import arrange
        bed = np.array([256.0, 256.0])
        excluded = [(np.array([0.0, 0.0]), np.array([18.0, 28.0]))]
        circle = trimesh.creation.cylinder(radius=112, height=3, sections=128)
        circle.apply_translation([0, 0, 1.5])
        self.assertEqual(len(arrange([('circle', circle)], bed, excluded, 256)), 1)
        square = trimesh.creation.box(extents=[224, 224, 3])
        square.apply_translation([0, 0, 1.5])
        with self.assertRaises(ValueError):
            arrange([('square', square)], bed, excluded, 256)
