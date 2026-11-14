"""Ensure a retained source catalog cannot repopulate the archived part set."""
import importlib.util
import os
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

PROJECT = Path(__file__).resolve().parents[1]
PART = "oobb_part_plate_circle_5_width_5_height_3_depth"


def load(name):
    spec = importlib.util.spec_from_file_location("pilot_test_" + name, PROJECT / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class PilotSelectionTests(unittest.TestCase):
    def test_population_writes_only_selected_definition(self):
        def part_id(option):
            return "_".join(str(option[f"taxonomy_{i}"]) for i in range(1, 8))
        writer = Mock()
        with patch.dict(sys.modules, {
            "oomp_populate_helper": SimpleNamespace(build_oomp_id=part_id, write_extras=writer),
            "working_oomp_populate_extra_detail": SimpleNamespace(main=Mock()),
        }):
            load("working_oomp_populate").main(filter=PART)
        options = writer.call_args.args[0]
        self.assertEqual([part_id(option) for option in options], [PART])

    def test_materialization_filters_existing_source_catalog(self):
        add_parts = Mock()
        with patch.dict(sys.modules, {
            "oomp": SimpleNamespace(add_parts=add_parts),
            "oomp_helper": SimpleNamespace(add_jinja_template=lambda **kwargs: 0),
            "oomlout_roboclick": SimpleNamespace(
                get_directory=lambda part: "parts/" + part["name"], get_url=lambda part: ""),
        }):
            module = load("working_oomp")
        with tempfile.TemporaryDirectory() as directory:
            for name in (PART, "oobb_part_plate_circle_3_width_3_height_3_depth"):
                source = Path(directory) / "parts_source" / name
                source.mkdir(parents=True)
                (source / "working.yaml").write_text("depth: 3\n")
            previous = os.getcwd()
            try:
                os.chdir(directory)
                with patch("time.sleep"):
                    module.main(filter=PART)
            finally:
                os.chdir(previous)
        self.assertEqual([part["name"] for part in add_parts.call_args.args[0]], [PART])

    def test_actions_do_not_visit_other_parts(self):
        module = load("working_action")
        runner = SimpleNamespace(run_folder=Mock())
        with tempfile.TemporaryDirectory() as directory:
            for name in (PART, "another_part"):
                (Path(directory) / name).mkdir()
            module.run_selected_folders(runner, directory=directory, filter=PART, mode="ai")
            runner.run_folder.assert_called_once_with(
                folder=os.path.join(directory, PART), filter=PART, mode="ai")


if __name__ == "__main__":
    unittest.main()
