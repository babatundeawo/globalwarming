import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]


class ClimateLearningContentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.build = (ROOT / "build.py").read_text(encoding="utf-8")
        cls.lab_js = (ROOT / "js" / "climate-lab.js").read_text(encoding="utf-8")

    def test_recommended_learning_pages_are_generated(self):
        for slug in ("data-explorer.html", "nigeria-climate.html", "stem-lab.html", "country-comparisons.html"):
            with self.subTest(slug=slug):
                self.assertIn('filename="%s"' % slug, self.build)

    def test_global_2026_partial_year_value_is_labelled(self):
        self.assertIn("Jan–Sep 2026", self.build)
        self.assertIn("1850–1900", self.build)
        self.assertIn("not a final 2026 annual value", self.build)

    def test_nigeria_observations_have_primary_source(self):
        self.assertIn("State+of+the+Climate+2025.pdf", self.build)
        self.assertIn("chart-nigeria-heat", self.build)

    def test_stem_lab_progress_is_local_only(self):
        self.assertIn("localStorage", self.lab_js)
        self.assertIn("gw-stem-lab-v1", self.lab_js)
        self.assertIn("It is not sent to a teacher", self.build)

    def test_country_comparison_scope_notes_are_present(self):
        self.assertIn("Land-use change is excluded", self.build)
        self.assertIn("not a personal footprint", self.build)
        self.assertIn("not the same as the renewable share of all energy use", self.build)


if __name__ == "__main__":
    unittest.main()
