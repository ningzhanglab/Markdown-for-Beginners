"""Run after a strict build: anchors, headings and the course catalog."""
import json
import re
from html.parser import HTMLParser
from pathlib import Path

site = Path("website/_site")


class Article(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.h1, self.depth = [], 0, 0

    def handle_starttag(self, tag, attrs):
        self.depth += tag == "article"
        if self.depth:
            if dict(attrs).get("id"):
                self.ids.append(dict(attrs)["id"])
            self.h1 += tag == "h1"

    def handle_endtag(self, tag):
        self.depth -= tag == "article"


pages = {}
for f in site.rglob("*.html"):
    parser = Article()
    parser.feed(f.read_text())
    pages[f.relative_to(site).as_posix()] = parser

# every anchor published before the redesign still resolves
for name, ids in json.loads(Path("website/tests/legacy_anchors.json").read_text()).items():
    assert name in pages, f"page removed: {name}"
    missing = [i for i in ids if i not in pages[name].ids and not i.startswith("__")]
    assert not missing, (name, missing)

for name, page in pages.items():
    if name == "404.html":
        continue
    # one "next" only: the course path, not the theme's menu-order footer
    assert "md-footer__link" not in (site / name).read_text(), (name, "theme footer pager")
    assert page.h1 == 1, (name, "h1", page.h1)
    duplicated = {i for i in page.ids if page.ids.count(i) > 1}
    assert not duplicated, (name, duplicated)

catalog = json.loads(Path("econ101.catalog.json").read_text())
assert catalog["schema"] == 1 and catalog["tool"] == "markdown"
ids = [item["id"] for item in catalog["items"]]
assert len(ids) == len(set(ids))
for item in catalog["items"]:
    assert re.fullmatch(r"markdown\.[a-z0-9]+(-[a-z0-9]+)*", item["id"]), item["id"]
    path, _, anchor = item["path"].partition("#")
    target = path if path.endswith(".html") else path + "index.html"
    assert target in pages, (item["id"], target)
    assert not anchor or anchor in pages[target].ids, (item["id"], anchor)
    assert set(item["requires"] + item["related"]) <= set(ids), item["id"]
for name, order in catalog["paths"].items():
    assert order and len(order) == len(set(order)) and set(order) <= set(ids), name
assert {"markdown.first-note", "markdown.headings", "markdown.tables", "markdown.data-dictionary"} <= set(ids)

downloads = site / "downloads" / "md"
for source in [*Path("03_Markdown_Templates").glob("Markdown_Template_*.md"), *Path("07_Examples/files").glob("*.md")]:
    assert (downloads / source.name).read_bytes() == source.read_bytes(), source
print(f"{len(pages)} pages: legacy anchors, single titles, {len(ids)} catalog targets and downloads agree.")
