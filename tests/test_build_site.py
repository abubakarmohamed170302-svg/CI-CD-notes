import tempfile
import unittest
from pathlib import Path

from app.build_site import build_site, render_site


class SiteBuilderTests(unittest.TestCase):
    def test_all_delivery_stages_are_rendered(self):
        html = render_site()
        for stage in ("Commit", "Test", "Build", "Deploy", "Verify"):
            self.assertIn(f"<li>{stage}</li>", html)

    def test_untrusted_stage_text_is_escaped(self):
        html = render_site(["<script>alert(1)</script>"])
        self.assertNotIn("<script>", html)
        self.assertIn("&lt;script&gt;", html)

    def test_output_file_is_created(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = build_site(Path(tmp) / "dist")
            self.assertEqual(result.name, "index.html")
            self.assertIn("DevOps Delivery Lab", result.read_text(encoding="utf-8"))

    def test_build_is_deterministic(self):
        self.assertEqual(render_site(), render_site())


if __name__ == "__main__":
    unittest.main()
