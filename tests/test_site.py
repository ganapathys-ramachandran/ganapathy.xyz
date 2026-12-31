"""Static checks for the site. Standard library only: python3 -m unittest discover tests"""

from __future__ import annotations

import sys
import unittest
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
sys.path.insert(0, str(ROOT / "tools"))
import stamp  # noqa: E402


class _Collector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.links: list[dict[str, str]] = []
        self.tags: list[str] = []
        self.metas: list[dict[str, str]] = []
        self.inline_scripts = 0

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        self.tags.append(tag)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "a":
            self.links.append(a)
        if tag == "meta":
            self.metas.append(a)
        if tag == "script":
            self.inline_scripts += 1


def _parse(name: str) -> _Collector:
    c = _Collector()
    c.feed((SITE / name).read_text(encoding="utf-8"))
    return c


class IndexPageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.page = _parse("index.html")

    def test_internal_anchors_resolve(self):
        for link in self.page.links:
            href = link.get("href", "")
            if href.startswith("#"):
                self.assertIn(href[1:], self.page.ids, f"broken anchor {href}")

    def test_external_links_are_https(self):
        for link in self.page.links:
            href = link.get("href", "")
            if href.startswith("#"):
                continue
            self.assertEqual(urlparse(href).scheme, "https", f"non-https link {href}")

    def test_new_tab_links_have_noopener(self):
        for link in self.page.links:
            if link.get("target") == "_blank":
                rel = set(link.get("rel", "").split())
                self.assertTrue({"noopener", "noreferrer"} <= rel, link.get("href"))

    def test_has_csp_and_no_scripts(self):
        csp = [m for m in self.page.metas if m.get("http-equiv", "").lower() == "content-security-policy"]
        self.assertEqual(len(csp), 1)
        self.assertIn("default-src 'none'", csp[0]["content"])
        self.assertEqual(self.page.inline_scripts, 0)

    def test_single_h1(self):
        self.assertEqual(self.page.tags.count("h1"), 1)


class AssetsTest(unittest.TestCase):
    def test_cname(self):
        self.assertEqual((SITE / "CNAME").read_text().strip(), "www.ganapathy.xyz")

    def test_stylesheet_exists(self):
        self.assertTrue((SITE / "styles.css").is_file())

    def test_local_images_exist_and_are_small(self):
        page = (SITE / "index.html").read_text(encoding="utf-8")
        import re
        for src in re.findall(r'<img[^>]+src="([^"]+)"', page):
            self.assertFalse(urlparse(src).scheme, f"image must be self-hosted: {src}")
            path = SITE / src
            self.assertTrue(path.is_file(), src)
            self.assertLess(path.stat().st_size, 200_000, f"{src} too large")



class CopyrightTests(unittest.TestCase):
    def test_the_page_says_when_it_was_published(self):
        source = (SITE / "index.html").read_text(encoding="utf-8")
        page = stamp.stamp(source, datetime(2026, 12, 31, 0, 5, tzinfo=timezone(timedelta(hours=5, minutes=30))))
        self.assertIn('Last updated <time datetime="2026-12-30T18:35Z">30 December 2026, 6:35 pm UTC</time>', page)
        self.assertNotIn("Last updated", source, "a time in the repository would go stale")
        with self.assertRaises(SystemExit):
            stamp.stamp(page, datetime.now(timezone.utc))  # no place left: say so, don't publish without it
        self.assertIn("python3 tools/stamp.py site/index.html", (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8"))

    def test_copyright_uses_the_same_full_name_as_the_other_sites(self):
        html = (Path(__file__).resolve().parent.parent / "site" / "index.html").read_text(encoding="utf-8")
        self.assertIn("<p>© 2026 Ganapathy Subramanian Ramachandran</p>", html)


class FunProjectsTests(unittest.TestCase):
    def test_one_fun_project_with_one_link(self):
        """One entry, not a list of every corner (the owner, 2026-12-29)."""
        html = (SITE / "index.html").read_text(encoding="utf-8")
        section = html.split('id="fun"')[1].split("</section>")[0]
        self.assertEqual(section.count("<li>"), 1)
        self.assertEqual([part.split('"')[0] for part in section.split('href="')[1:]], ["https://kids.amuse.chat"])


if __name__ == "__main__":
    unittest.main()
