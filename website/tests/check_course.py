"""Run after prepare.py from the repository root."""
import html
import json
import re
from pathlib import Path

docs = Path("website/_docs")
note = Path("00_Start_Here/Markdown_First_Note.md").read_text()
practice = (docs / "start-here/practice.md").read_text()
assert html.unescape(re.search(r"<textarea[^>]*>(.*?)</textarea>", practice, re.S)[1]) == note
assert html.escape(note) in (docs / "index.md").read_text()
assert note in Path("README.md").read_text()
examples = json.loads((docs / "assets/starters.json").read_text())
templates = sorted(Path("03_Markdown_Templates").glob("Markdown_Template*.md"))
assert len(templates) == 6
assert [x["text"] for x in examples[:7]] == [note] + [p.read_text() for p in templates]
pdfs = list(Path(".").glob("0*/*.pdf"))
assert len(pdfs) >= 12
for p in pdfs:
    assert p.read_bytes().startswith(b"%PDF")
    assert (docs / "downloads" / p.name).read_bytes() == p.read_bytes()
deep = (docs / "deep.md").read_text()
assert set(map(int, re.findall(r"beginner-handbook.md#(\d+)-", deep))) == set(range(1, 75))
for page in docs.rglob("*.md"):
    assert "{{SOURCE}}" not in page.read_text()
assert [x["id"] for x in examples[7:]] == ["brief", "readme"]
import sys
sys.path.insert(0, "website")
import pairs
for page in [Path("06_Reference/Markdown_Quick_Card.md"), *Path("04_Lessons").glob("*.md")]:
    if "<!-- see -->" in page.read_text():
        pairs.check(page.read_text())
print("Course sources, 74 sections, nine starters and printable downloads agree.")
