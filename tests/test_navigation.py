"""Navigation migration, canonical links and safe regeneration."""
from pathlib import Path
import re
import tempfile
import unittest
from urllib.parse import unquote

import yaml
import working_navigation as navigation


class NavigationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.parts = self.root / "parts"
        self.part_id = "oobb_part_plate_circle_5_width_5_height_3_depth"
        self.part = self.parts / self.part_id
        self.part.mkdir(parents=True)
        self.data = {"id": self.part_id, "width": 5, "height": 5, "depth": 3,
                     "taxonomy_1": "oobb", "taxonomy_2": "plate", "taxonomy_3": "5_width",
                     "extra_details": {"notes": "All details are retained"}}
        self.write_metadata()
        (self.part / "3dpr_solidcraft.stl").write_bytes(b"test mesh")

    def write_metadata(self):
        (self.part / "working.yaml").write_text(yaml.safe_dump(self.data), encoding="utf-8")

    def test_migration_removes_copies_and_every_link_resolves(self):
        obsolete = self.root / "navigation_oobb/obsolete"
        obsolete.mkdir(parents=True)
        (obsolete / "large.stl").write_bytes(b"old duplicate")
        navigation.generate_navigation(self.parts)
        leaf = self.root / "navigation_oobb/oobb/plate/5_width"
        self.assertEqual({p.name for p in leaf.iterdir()}, {"README.md", "oomp_id.txt", "3dpr_solidcraft.stl"})
        self.assertEqual((leaf / "oomp_id.txt").read_text(), self.part_id + "\n")
        self.assertFalse(obsolete.exists())
        self.assertEqual((leaf / "3dpr_solidcraft.stl").read_bytes(), (self.part / "3dpr_solidcraft.stl").read_bytes())
        self.assertIn("All details are retained", (leaf / "README.md").read_text())
        category = leaf.parent / "README.md"
        self.assertIn(f"({navigation.link(self.part, category)}/)", category.read_text())
        for page in self.root.rglob("*.md"):
            self.assertNotIn("| File | Bytes |", page.read_text())
            for target in re.findall(r'\]\(([^)]+)\)', page.read_text()):
                self.assertTrue((page.parent / unquote(target)).exists(), (page, target))
                self.assertFalse(target.endswith("README.md"), (page, target))
        for page in (self.root / "README.md", self.part / "README.md"):
            headings = re.findall(r'^## (.+)$', page.read_text(), flags=re.M)
            self.assertEqual(headings, ["Details", "Parts", "Assembly"] if page == self.root / "README.md" else ["Summary", "Details", "Parts", "Assembly"])

    def test_regeneration_is_stable_and_preserves_manual_readme_text(self):
        (self.part / "README.md").write_text("Personal assembly notes.\n")
        navigation.generate_navigation(self.parts)
        before = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        navigation.generate_navigation(self.parts)
        after = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        self.assertEqual(before, after)
        self.assertIn("Personal assembly notes.", (self.part / "README.md").read_text())

    def test_invalid_taxonomy_leaves_existing_navigation_untouched(self):
        self.data["taxonomy_2"] = "../../outside"
        self.write_metadata()
        old = self.root / "navigation_oobb/README.md"
        old.parent.mkdir()
        old.write_text("Keep this until validation succeeds")
        with self.assertRaisesRegex(ValueError, "Unsafe navigation"):
            navigation.generate_navigation(self.parts)
        self.assertEqual(old.read_text(), "Keep this until validation succeeds")

    def test_root_skips_single_child_categories_and_omits_part_table(self):
        second = self.parts / "another_part"
        second.mkdir()
        (second / "working.yaml").write_text(yaml.safe_dump({**self.data,
            "id": "another_part", "taxonomy_3": "7_width"}))
        (second / "3dpr_solidcraft.stl").write_bytes(b"second mesh")
        navigation.generate_navigation(self.parts)
        content = (self.root / "README.md").read_text()
        self.assertIn("(navigation_oobb/oobb/plate/)", content)
        self.assertNotIn("| Part / full OOMP ID |", content)
        self.assertNotIn("another_part", content)

    def test_malformed_readme_markers_stop_before_replacing_navigation(self):
        (self.part / "README.md").write_text(navigation.START)
        with self.assertRaisesRegex(ValueError, "Malformed README"):
            navigation.generate_navigation(self.parts)
        self.assertFalse((self.root / "navigation_oobb").exists())


if __name__ == "__main__":
    unittest.main()
