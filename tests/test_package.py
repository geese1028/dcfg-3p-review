"""Check the two distributions and the arithmetic in the worked report."""

import json
import re
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILL = "skills/dcfg-3p"
PLUGIN = "plugins/dcfg-3p-review"


class PackageTest(unittest.TestCase):
    def test_marketplace_and_plugin(self):
        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_bytes())
        entry, = catalog["plugins"]
        self.assertEqual(catalog["name"], "dcfg")
        self.assertEqual(entry["source"]["path"], "./" + PLUGIN)
        with ZipFile(ROOT / "downloads/dcfg-3p-review.zip") as package:
            files = set(package.namelist())
            self.assertEqual(len(files), len(package.infolist()))
            self.assertIsNone(package.testzip())
            manifest = json.loads(package.read("plugin.json"))
            self.assertEqual(manifest["name"], entry["name"])
            self.assertEqual(manifest["license"], "MIT")
            self.assertIn(f"{SKILL}/SKILL.md", files)
            interface = manifest["extensions"]["com.openai"]["interface"]
            for key in ("composerIcon", "logo"):
                self.assertIn(interface[key].removeprefix("./"), files)
            for name in files:
                self.assertEqual(package.read(name), (ROOT / PLUGIN / name).read_bytes())

    def test_role_bodies_and_scoring(self):
        refs = ROOT / PLUGIN / SKILL / "references"
        with ZipFile(ROOT / "downloads/dcfg-3p-skills.zip") as package:
            for role in ("review", "discipline", "walkthrough", "synthesis"):
                name = f"dcfg-3p-{role}"
                text = package.read(name + "/SKILL.md").decode()
                _, header, body = text.split("---\n", 2)
                self.assertIn(f"name: {name}\n", header)
                self.assertEqual(package.read(name + "/LICENSE"), (ROOT / "LICENSE").read_bytes())
                body = body.replace("](references/scoring.md)", "](scoring.md)")
                self.assertEqual(body.strip(), (refs / (role + ".md")).read_text(encoding="utf-8").strip())
            self.assertEqual(package.read("dcfg-3p-review/references/scoring.md"),
                             (refs / "scoring.md").read_bytes())

    def test_report_score_and_visual_cap(self):
        report = (ROOT / "examples/sample-report.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| (\d\d) [^|]+\| ([\d.]+) \|", report, re.MULTILINE)
        self.assertEqual([int(n) for n, _ in rows], list(range(1, 11)))
        scores = [float(s) for _, s in rows]
        self.assertTrue(set(scores) <= {0, 0.5, 1})
        self.assertLessEqual(max(scores[3:6]), 0.5)  # The sample provides no figures.
        self.assertIn(f"**{sum(scores):g} / 10", report)

    def test_english_distribution(self):
        # Check the sources and both archives, including metadata and filenames.
        non_english = re.compile(r"[\u3000-\u303f\u3400-\u9fff\uf900-\ufaff\uff01-\uffef]|zh[-_]cn", re.I)

        def check(name, data):
            self.assertIsNone(non_english.search(name), name)
            self.assertIsNone(non_english.search(data.decode("utf-8")), name)

        for folder in ("docs", "examples", "plugins", "roles", "tests", "tools", ".agents"):
            for source in (ROOT / folder).rglob("*"):
                if source.is_file() and source.suffix in {".md", ".py", ".json", ".yaml", ".svg"}:
                    check(source.relative_to(ROOT).as_posix(), source.read_bytes())
        for readme in ROOT.glob("README*"):
            check(readme.name, readme.read_bytes())
        for archive in (ROOT / "downloads").glob("*.zip"):
            with ZipFile(archive) as package:
                for name in package.namelist():
                    check(name, package.read(name))


if __name__ == "__main__":
    unittest.main()
