import json
import unittest
from pathlib import Path

from scripts.build_site import Page, Site, build_concept, build_guide, build_home
from scripts.check_site_links import Document


class ReadingPathsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.site = Site()
        cls.path = cls.site.pages["guides/reading-paths"]

    def test_reader_jobs_work_in_html_and_markdown(self):
        routes = [
            "../briefings/automotive/index",
            "../briefings/automotive/friday/index",
            "../concepts/automotive-can",
            "../concepts/in-vehicle-ids-evaluation",
            "../concepts/vehicle-trust-anchors",
            "../concepts/ota-recovery-and-regression-testing",
            "../sources/deep-defence-on-wheels-dual-ids-in-vehicle-network-security-2026-10-05",
        ]
        rendered = Document(build_guide(self.site, self.path))
        for route in routes:
            with self.subTest(route=route):
                md = route + ".md"
                self.assertIn(f"]({md})", self.path.body)
                self.assertTrue((self.path.src.parent / md).is_file())
                self.assertIn(route + ".html", rendered.links)
        self.assertIn("https://www.iso.org/standard/70918.html", rendered.links)
        self.assertIn("https://unece.org/transport/vehicle-regulations-wp29/standards/addenda-1958-agreement-regulations-141-160", rendered.links)
        self.assertIn("guides/reading-paths.html", Document(build_home(self.site)).links)

    def test_backlinks_use_the_same_edges_as_json(self):
        d = json.loads(self.site.graph_json())
        ids = {p["id"] for p in d["pages"]}
        for link in d["links"]:
            self.assertIn(link["from"], ids)
            self.assertIn(link["to"], ids)
            self.assertNotEqual(link["from"], link["to"])
        target = "concepts/in-vehicle-ids-evaluation"
        self.assertIn({"from": self.path.rel, "to": target}, d["links"])
        html = build_concept(self.site, self.site.pages[target])
        self.assertIn("Linked from", html)
        self.assertIn("../guides/reading-paths.html", Document(html).links)
        self.assertFalse(any(id.startswith("sources/") for id in ids))

    def test_mentions_and_code_are_not_edges(self):
        source = Page(Path("wiki/guides/reading-paths.md"), self.path.rel, {}, """
Automotive CAN is not an edge.
`[[concepts/automotive-can]]`
<!-- [[concepts/v2x-security]] -->
~~~
[[concepts/gnss-spoofing]]
~~~
[[concepts/automotive-tara|an actual link]]
[actual link](../concepts/automotive-tara.md)
""")
        self.assertEqual(self.site.explicit_neighbors(source), ["concepts/automotive-tara"])
