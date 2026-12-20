"""Loyiha papkasida python -m unittest -v bilan sinang."""

import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest

import content

ROOT = Path(__file__).resolve().parent


class PortfolioTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=15).run()
        cls.page = "\n".join(block.value for block in cls.app.markdown)

    def test_profile(self):
        self.assertFalse(self.app.exception)
        self.assertIn(content.NAME, self.app.title[0].value)
        self.assertIn(content.INTRO, self.page)
        for name, _, url in content.SOCIALS:
            self.assertIn(name, self.page)
            self.assertIn(url, self.page)

    def test_education_and_experience(self):
        self.assertEqual(content.EDUCATION[0]["name"], "Mohirdev")
        self.assertEqual(content.EXPERIENCE[0]["name"], "Najot Ta’lim")
        self.assertEqual(content.ACHIEVEMENTS[0]["name"], "Muhandislik.uz")
        position = 0
        for items in (content.EDUCATION, content.EXPERIENCE, content.ACHIEVEMENTS):
            years = [int(item["date"][:4]) for item in items]
            self.assertEqual(years, sorted(years, reverse=True))
            for item in items:
                position = self.page.index(item["direction"], position) + len(item["direction"])
                self.assertIn(item["date"], self.page)
                if item.get("technologies"):
                    self.assertIn(", ".join(item["technologies"]), self.page)
                if item.get("topics"):
                    self.assertIn(", ".join(item["topics"]), self.page)

    def test_sections(self):
        sections = [h.value.split(":primary")[0] for h in self.app.header]
        self.assertEqual(
            sections,
            ["Ta’lim", "Ish tajribasi", "Yutuqlar", "Amaliy loyihalar", "Ko‘nikmalar", "Sertifikatlar"],
        )
        self.assertNotIn("Men haqimda", self.page)
        self.assertFalse(self.app.radio)
        self.assertFalse(self.app.segmented_control)
        for project in content.PROJECTS:
            self.assertIn(project["description"], self.page)
            self.assertIn(project["role"], self.page)
            self.assertIn(project["url"], self.page)
            self.assertTrue((ROOT / "assets" / project["image"]).is_file())

    def test_skills_and_certificates(self):
        for group in content.SKILLS.values():
            self.assertIn(", ".join(group), self.page)
        for date, title, issuer, url in content.CERTIFICATES:
            self.assertIn(f"[{title}]({url})", self.page)
            self.assertIn(date, self.page)
            self.assertIn(issuer, self.page)


if __name__ == "__main__":
    unittest.main()
