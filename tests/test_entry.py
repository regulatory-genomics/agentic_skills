import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Entry(unittest.TestCase):
    def test_site_specific_entry(self):
        guide = (ROOT / "skm/SKILL.md").read_text()
        self.assertIn("references/index.json", guide)
        self.assertIn("skm-next", guide)
        self.assertNotIn("regulatory-genomics.github.io", guide)
        self.assertIn("--index", guide)
        self.assertIn("use", guide)
        self.assertNotIn("defaults", json.loads((ROOT / "plugins.json").read_text()))
