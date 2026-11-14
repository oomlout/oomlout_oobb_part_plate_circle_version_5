"""Protect native finishing order, placement and the shared compiler boundary."""
import copy
import importlib.util
from pathlib import Path
import sys
from types import ModuleType
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("_circle_rounding_test", Path(__file__).resolve().parents[1] / "components/rounded_circle/working.py")
rounding = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rounding)
compile_rounded_circle, native_rounding = rounding.compile_rounded_circle, rounding.native_rounding


class RoundedCircleTests(unittest.TestCase):
    def test_rounding_follows_drilling_and_keeps_source_and_trace_indices(self):
        for depth in (3, 6):
            with self.subTest(depth=depth):
                pos = [7, -4, 2]
                components = [dict(type="positive", shape="cylinder", r=20.5, h=depth, pos=pos)]
                if depth == 6:
                    components.append(dict(type="positive", shape="cylinder", r=22, h=3, pos=[7, -4, 3.5]))
                for z in sorted({3.5, 2 + depth - 1.5}):
                    components.append(dict(type="positive", shape="oring", id=19, depth=3, pos=[7, -4, z]))
                components.append(dict(type="negative", shape="cylinder", r=3, h=depth, pos=pos))
                thing = {"components": components, "trace": [{"component_range": [len(components)-1, len(components)]}]}
                untouched = copy.deepcopy(thing)
                inputs = []

                def compiler(value):
                    inputs.append(copy.deepcopy(value))
                    return dict(tree=copy.deepcopy(value["components"]),
                                commands=[{"command": "solid.hole", "params": {}}],
                                parameters={}, definitions=[], boolean_optimizations=[], result_bodies=["plate"])

                plan = compile_rounded_circle(thing, compiler)
                self.assertEqual(thing, untouched)
                self.assertEqual(plan["tree"], components)
                self.assertEqual(inputs[1]["trace"], thing["trace"])
                self.assertEqual(len(inputs[1]["components"]), len(components))
                self.assertEqual(inputs[1]["components"][-1], components[-1])
                self.assertEqual(inputs[1]["components"][0]["r"], 22)
                self.assertTrue(all(item == [] for item in inputs[1]["components"][1:-1]))
                names = [c["command"] for c in plan["commands"]]
                self.assertLess(names.index("solid.hole"), names.index("solid.fillet"))
                fillet_index = names.index("solid.fillet")
                self.assertEqual(plan["commands"][fillet_index]["params"]["edges"], [[29, -4, 2], [29, -4, 2 + depth]])
                self.assertEqual(plan["commands"][-1]["params"]["feature"]["command_index"], fillet_index)

    def test_unrecognized_body_is_not_optimized(self):
        thing = {"components": [dict(type="positive", shape="cylinder", r=20.5, h=3, pos=[0, 0, 0])]}
        with self.assertRaisesRegex(ValueError, "Unrecognized"):
            compile_rounded_circle(thing, lambda value: self.fail("must fail before compiling"))

    def test_shared_compiler_is_restored_on_failure(self):
        package = ModuleType("oobb_solidcraft")
        pipeline = ModuleType("oobb_solidcraft.pipeline")
        original = lambda thing: thing
        pipeline.compile_thing = original
        package.pipeline = pipeline
        with patch.dict(sys.modules, {"oobb_solidcraft": package, "oobb_solidcraft.pipeline": pipeline}):
            with self.assertRaisesRegex(RuntimeError, "stopped"):
                with native_rounding():
                    self.assertIsNot(pipeline.compile_thing, original)
                    raise RuntimeError("stopped")
            self.assertIs(pipeline.compile_thing, original)
