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
