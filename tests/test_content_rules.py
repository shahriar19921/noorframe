from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class NooRFrameRepositoryTests(unittest.TestCase):
    def read(self, relative_path: str) -> str:
        path = ROOT / relative_path
        self.assertTrue(path.is_file(), f"Missing required file: {relative_path}")
        return path.read_text(encoding="utf-8")

    def test_skill_frontmatter_and_identity(self):
        skill = self.read("SKILL.md")
        self.assertTrue(skill.startswith("---\n"))
        self.assertRegex(skill, r"(?m)^name: noorframe$")
        self.assertRegex(skill, r"(?m)^description: .+")

    def test_skill_requires_source_first_accuracy(self):
        skill = self.read("SKILL.md").lower()
        for phrase in ("accuracy before emotion", "verify", "[verify source]", "never depict allah", "never depict prophets"):
            self.assertIn(phrase, skill)

    def test_all_templates_have_core_production_sections(self):
        for template in ("templates/youtube-shorts.md", "templates/cinematic-longform.md", "templates/quranic-stories.md", "templates/scene-production-sheet.md"):
            content = self.read(template).lower()
            self.assertTrue(any(term in content for term in ("voiceover", "script", "narration")), template)
            self.assertTrue(any(term in content for term in ("visual", "scene", "shot")), template)

    def test_v020_reference_pack_exists(self):
        for reference in ("references/cinematic-presets.md", "references/voice-direction.md", "references/motion-prompt-packs.md"):
            self.read(reference)

    def test_v020_example_and_preview_exist(self):
        self.read("examples/rain-and-dua-production.md")
        self.read("docs/previews/README.md")
        self.assertTrue((ROOT / "docs/previews/storyboard-preview.svg").is_file())

    def test_references_exist(self):
        for reference in ("references/visual-language.md", "references/islamic-guidelines.md", "references/camera-directions.md", "references/storytelling-framework.md"):
            self.read(reference)

    def test_examples_are_source_cautious_and_symbolic(self):
        for example in ("examples/story-of-musa.md", "examples/story-of-yusuf.md"):
            content = self.read(example).lower()
            self.assertTrue("symbolic" in content or "verify" in content, example)
            self.assertTrue("never depict" in content or "no human" in content, example)

    def test_readme_documents_installation_testing_and_v020(self):
        readme = self.read("README.md")
        self.assertIn("Claude Code", readme)
        self.assertIn("ChatGPT", readme)
        self.assertIn("v0.2.0", readme)
        self.assertIn("python -m unittest discover -s tests -v", readme)
        self.assertTrue((ROOT / "LICENSE").is_file())

    def test_no_broken_relative_markdown_links(self):
        pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
        for path in ROOT.rglob("*.md"):
            for target in pattern.findall(path.read_text(encoding="utf-8")):
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                local = (path.parent / target.split("#", 1)[0]).resolve()
                self.assertTrue(local.exists(), f"Broken link in {path.relative_to(ROOT)}: {target}")


if __name__ == "__main__":
    unittest.main()
