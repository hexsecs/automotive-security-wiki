import tempfile
import unittest
from pathlib import Path

from scripts.check_site_links import check


class SiteLinksTest(unittest.TestCase):
    def test_project_relative_links_and_anchors(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            sub = root / "nested"
            sub.mkdir()
            (root / "index.html").write_text('<h1 id="read">Read</h1>')
            (sub / "index.html").write_text(
                '<a href="../index.html#read">OK</a>'
                '<a href="../index.html#missing">Bad anchor</a>'
                '<a href="missing.html">Bad route</a>'
                '<a href="https://example.org/x">External</a>'
            )
            self.assertEqual(check(root), [
                "nested/index.html: ../index.html#missing",
                "nested/index.html: missing.html",
            ])

    def test_empty_output_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(check(Path(directory)), ["No generated HTML found"])
