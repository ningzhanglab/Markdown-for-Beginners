#!/usr/bin/env python3
"""Build website/_docs from the Markdown files that live in the repository folders.

The original .md files stay the single source of truth. This script only copies
them (with small, mechanical adjustments for the website) so there is nothing to
keep in sync by hand.

Run from anywhere:   python website/prepare.py
"""
import html
import json
import os
import re
import shutil
import sys

import markdown

import pairs

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, "_docs")

H = "01_Markdown_Handbooks"
C = "02_Markdown_Cheat_Sheets"
T = "03_Markdown_Templates"
S = "00_Start_Here"
L = "04_Lessons"
TOPICS = "05_Topics"
R = "06_Reference"
E = "07_Examples"

LESSONS = {
    "Install_and_First_Note": "start", "Read_the_Marks": "read-the-marks", "Fix_the_Page": "fix-the-page",
    "Other_Programs": "other-programs", "Notebooks": "notebooks", "AI_Text": "ai-text", "AI_Changes": "ai-changes", "AI_Request": "ai-request", "Word_and_PDF": "word-and-pdf",
    "Headings": "headings", "Lists_and_Tasks": "lists", "Links_and_Images": "links-and-images",
    "Code_and_Tables": "code-and-tables", "Finish_a_README": "finish-a-readme",
    "Data_Dictionary": "data-dictionary", "Research_Folder": "research-folder", "Reading_Notes": "reading-notes",
}
TOPIC_SLUGS = [
    "headings", "paragraphs-and-line-breaks", "emphasis", "lists", "links", "paths-and-images", "code",
    "tables", "escaping", "math", "academic-extensions", "html-comments", "diagrams", "flavors",
]
EXAMPLES = ["project-readme", "reading-card", "interview-record", "research-log", "data-dictionary",
            "analysis-plan", "ai-instructions"]

# source file (relative to repo root) -> page path inside the site
PAGES = {
    f"{S}/Markdown_Organize_Notes.md": "start-here/organize.md",
    f"{S}/Markdown_Read_Instructions.md": "start-here/instructions.md",
    f"{S}/Markdown_Save_Your_Note.md": "start-here/save.md",
    f"{H}/README.md": "deep.md",
    f"{S}/Markdown_First_Note.md": "start-here/first-note.md",
    f"{S}/Markdown_Practice_Exercises.md": "start-here/exercises.md",
    f"{S}/Markdown_Troubleshooting.md": "start-here/troubleshooting.md",
    f"{S}/Markdown_Glossary.md": "start-here/glossary.md",
    f"{C}/Markdown_Simple_Cheat_Sheet.md": "cheat-sheets/simple.md",
    f"{C}/Markdown_Advanced_Cheat_Sheet.md": "cheat-sheets/advanced.md",
    f"{H}/Markdown_Beginner_Handbook.md": "handbooks/beginner-handbook.md",
    f"{H}/Markdown_Setup_and_Editors_Guide.md": "handbooks/setup-and-editors.md",
    f"{L}/README.md": "learn/index.md",
    **{f"{L}/Markdown_{name}.md": f"learn/{slug}.md" for name, slug in LESSONS.items()},
    f"{TOPICS}/README.md": "topics/index.md",
    **{f"{TOPICS}/{slug}.md": f"topics/{slug}.md" for slug in TOPIC_SLUGS},
    f"{R}/README.md": "reference/index.md",
    f"{R}/Markdown_Quick_Card.md": "reference/quick-card.md",
    f"{R}/renderers.md": "reference/renderers.md",
    f"{E}/README.md": "examples/index.md",
    **{f"{E}/{slug}.md": f"examples/{slug}.md" for slug in EXAMPLES},
}

# repository links that point at a folder page or a page built elsewhere
ALIASES = {
    "README.md": "index.md",
    L: "learn/index.md",
    TOPICS: "topics/index.md",
    f"{T}/README.md": "templates.md",
    "website/pages/practice.md": "start-here/practice.md",
}

# pages written as one long file with several top-level headings; True adds a page title
SECTIONED = {
    f"{H}/Markdown_Beginner_Handbook.md": True,
    f"{H}/Markdown_Setup_and_Editors_Guide.md": False,
    f"{C}/Markdown_Simple_Cheat_Sheet.md": True,
    f"{C}/Markdown_Advanced_Cheat_Sheet.md": True,
}

# files that other pages may mention by name -> (page path, link label)
NAMED = {
    "Markdown_Glossary": ("start-here/glossary.md", "Glossary"),
    "Markdown_Troubleshooting": ("start-here/troubleshooting.md", "Why doesn't mine look right?"),
    "Markdown_Practice_Exercises": ("start-here/exercises.md", "Practice Exercises"),
    "Markdown_Simple_Cheat_Sheet": ("cheat-sheets/simple.md", "Simple Cheat Sheet"),
    "Markdown_Advanced_Cheat_Sheet": ("cheat-sheets/advanced.md", "Advanced Cheat Sheet"),
    "Markdown_Beginner_Handbook": ("handbooks/beginner-handbook.md", "Beginner Handbook"),
    "Markdown_Setup_and_Editors_Guide": ("handbooks/setup-and-editors.md", "Setup and Editors Guide"),
}

def discover_pdfs():
    found = []
    for folder in (S, H, C, T, R):
        d = os.path.join(ROOT, folder)
        for name in sorted(os.listdir(d)):
            if name.endswith(".pdf"):
                found.append(f"{folder}/{name}")
    return found


TEMPLATES = [
    ("Minimal note", "A very simple note.", f"{T}/Markdown_Template_01_Minimal_Note.md"),
    ("Research notes", "Daily research log. The R example is optional.", f"{T}/Markdown_Template_02_Research_Notes.md"),
    ("Project README", "Describe a project on GitHub.", f"{T}/Markdown_Template_03_Project_README.md"),
    ("Class notes", "Notes for a class or lecture.", f"{T}/Markdown_Template_04_Class_Notes.md"),
    ("Weekly plan", "A weekly plan with daily task lists.", f"{T}/Markdown_Template_05_Weekly_Plan.md"),
    ("Meeting notes", "Decisions and action items from a meeting.", f"{T}/Markdown_Template_06_Meeting_Notes.md"),
]

def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def write(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def page_title(src):
    """PDF build settings live in build/<name>.yaml; the title there names the page."""
    yml = os.path.join(ROOT, "build", os.path.basename(src)[:-3] + ".yaml")
    if os.path.exists(yml):
        with open(yml, encoding="utf-8") as f:
            m = re.search(r'^title:\s*"?(.*?)"?\s*$', f.read(), re.M)
        if m:
            return m.group(1)
    return None


def open_details(text):
    """GitHub shows <details> as-is; MkDocs needs markdown="1" to format what is inside."""
    return outside_fences(text, lambda part: re.sub(r"<details>", '<details markdown="1">', part))


def outside_fences(text, fn):
    """Apply fn to the parts of text that are not inside fenced code blocks."""
    out, buf, fence = [], [], None
    for line in text.split("\n"):
        m = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence is None and m:
            out.append(fn("\n".join(buf))) if buf else None
            buf = []
            fence = m.group(1)
            out.append(line)
        elif fence is not None:
            out.append(line)
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and line.strip() == m.group(1):
                fence = None
        else:
            buf.append(line)
    if buf:
        out.append(fn("\n".join(buf)))
    return "\n".join(out)


def link_named_files(text, page):
    """Turn mentions like `../05_X/Markdown_Simple_Cheat_Sheet.pdf` into links to the page."""
    here = os.path.dirname(page)
    pat = re.compile(
        r"(?P<wrap>`|\*\*)(?:\.\./)?(?:\d\d_[A-Za-z_]+/)?(?P<stem>Markdown_[A-Za-z_]+)\.(?:pdf|md)(?P=wrap)"
    )

    def repl(m):
        target = NAMED.get(m.group("stem"))
        if not target or target[0] == page:
            return m.group(0)
        rel = os.path.relpath(target[0], here or ".").replace(os.sep, "/")
        label = f"**{target[1]}**" if m.group("wrap") == "**" else target[1]
        return f"[{label}]({rel})"

    return outside_fences(text, lambda part: pat.sub(repl, part))


def pdf_note(src, page):
    pdf = src[:-3] + ".pdf"
    if not os.path.exists(os.path.join(ROOT, pdf)):
        return ""
    rel = os.path.relpath("downloads/" + os.path.basename(pdf), os.path.dirname(page)).replace(os.sep, "/")
    return f"*Printable version: [download the PDF]({rel}).*\n"


def add_after_first_heading(body, note):
    if not note:
        return body
    lines = body.split("\n")
    for i, line in enumerate(lines):
        if line.startswith("# "):
            return "\n".join(lines[: i + 1] + ["", note] + lines[i + 1:])
    return note + "\n" + body


def fence_for(text):
    longest = max([len(m) for m in re.findall(r"`+", text)] + [2])
    return "`" * (longest + 1)


def course_links(body, src, page):
    """Translate repository links without changing literal examples."""
    def target(m):
        path = os.path.normpath(os.path.join(os.path.dirname(src), m[1])).replace(os.sep, "/")
        dest = PAGES.get(path) or ALIASES.get(path)
        if path.endswith(".pdf") and os.path.exists(os.path.join(ROOT, path)):
            dest = "downloads/" + os.path.basename(path)
        if not dest:
            return m[0]
        return "](" + os.path.relpath(dest, os.path.dirname(page) or ".").replace(os.sep, "/") + re.sub("-+", "-", m[2]) + ")"

    def translate(part):
        # leave inline code alone: it shows syntax, it is not a link
        pieces = re.split(r"(`+[^`\n]*`+)(?!\])", part)
        for i in range(0, len(pieces), 2):
            pieces[i] = re.sub(r"\]\(([^()#\s]+?)(#[^)]*|)\)", target, pieces[i])
        return "".join(pieces)

    return outside_fences(body, translate)


def slugify(text):
    text = re.sub(r"[`*]", "", text)
    text = re.sub(r"[^\w\s-]", "", text).strip().lower()
    return re.sub(r"[-\s]+", "-", text)


def demo_headings(text):
    """Headings between <!-- demo --> markers show a rendered example.

    They keep their old anchor but must not become headings of this page.
    """
    def plain(m):
        lines = []
        for line in m[1].split("\n"):
            h = re.match(r"^(#{1,6}) (.+)$", line)
            if h:
                lines.append(f'<p class="demo-h demo-h{len(h[1])}" id="{slugify(h[2])}">{html.escape(h[2])}</p>\n')
            else:
                lines.append(line)
        return "\n".join(lines)

    return re.sub(r"<!-- demo -->\n(.*?)<!-- /demo -->", plain, text, flags=re.S)


def demote(text, title=None):
    """One page title; every later heading moves down one level."""
    seen = [bool(title)]

    def shift(part):
        def one(m):
            if not seen[0]:
                seen[0] = True
                return m[0]
            return "#" * min(len(m[1]) + 1, 6) + " "
        return re.sub(r"(?m)^(#{1,6}) ", one, part)

    body = outside_fences(text, shift)
    return f"# {title}\n\n{body}" if title else body


def handbook_sections():
    """{number: markdown} for the 74 numbered sections."""
    sections, current, fence = {}, None, None
    for line in demo_headings(read(f"{H}/Markdown_Beginner_Handbook.md")).split("\n"):
        m = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence is None:
            head = re.match(r"^# (\d+)\. ", line)
            if head:
                current = int(head[1])
                sections[current] = []
            elif line.startswith("# "):
                current = None
            if m:
                fence = m[1]
        elif m and line.strip() == m[1] and m[1][0] == fence[0] and len(m[1]) >= len(fence):
            fence = None
        if current:
            sections[current].append(line)
    return {n: re.sub(r"\n+---\s*$", "", "\n".join(lines).rstrip()) for n, lines in sections.items()}


def with_handbook(body, page, sections):
    """Append the handbook sections a topic names. The handbook stays the indexed copy."""
    m = re.search(r"<!-- handbook: ([\d, ]+) -->\n", body)
    if not m:
        return body
    parts = []
    for number in map(int, m[1].split(",")):
        part = course_links(sections[number], f"{H}/Markdown_Beginner_Handbook.md", page)
        parts.append(outside_fences(part, lambda p: re.sub(r"(?m)^(#{1,5}) ", r"##\1 ", p)[:]))
    handbook = os.path.relpath("handbooks/beginner-handbook.md", os.path.dirname(page)).replace(os.sep, "/")
    return (
        body.replace(m[0], "")
        + f"\n\n## Learn why\n\nFrom the [complete handbook]({handbook}), sections {m[1].strip()}.\n\n"
        + '<div class="from-handbook" markdown="1" data-search-exclude data-pagefind-ignore>\n\n'
        + "\n\n".join(parts)
        + "\n\n</div>\n"
    )


def download(name):
    """A link that saves a plain-text copy (hooks.py puts the file in the site)."""
    return f'<a href="../../downloads/md/{name}" download>Download {name}</a>'


def with_example(body):
    m = re.search(r"<!-- example: ([\w-]+) -->", body)
    if not m:
        return body
    out = []
    for kind, label in (("filled", "Finished example"), ("blank", "Blank copy")):
        name = f"{m[1]}-{kind}.md"
        text = read(f"{E}/files/{name}").rstrip("\n") + "\n"
        fence = fence_for(text)
        out.append(f"## {label}\n\n{fence}markdown\n{text}{fence}\n\n{download(name)}\n")
    body = body.replace(m[0], "\n".join(out))
    return re.sub(r"(?m)^\[Finished example\].*\[Blank copy\].*\n", "", body)


def load_catalog():
    with open(os.path.join(ROOT, "econ101.catalog.json"), encoding="utf-8") as f:
        return json.load(f)


def finder_table(catalog):
    """Visible without scripts; course.js adds a filter box."""
    rows = []
    for item in catalog["items"]:
        if item["kind"] not in ("topic", "error"):
            continue
        path, _, anchor = item["path"].partition("#")
        href = "../" + path + ("#" + anchor if anchor else "")
        words = ", ".join(html.escape(a) for a in item["aliases"])
        marks = " ".join(f"<code>{html.escape(x)}</code>" for x in item["literals"])
        rows.append(f'<tr><td><a href="{href}">{html.escape(item["title"])}</a></td><td>{marks}</td><td>{words}</td></tr>')
    return (
        '\n## Find a symbol or problem\n\n<div id="finder" markdown="0">\n<table>\n'
        "<thead><tr><th>Answer</th><th>Symbols</th><th>Also called</th></tr></thead>\n<tbody>\n"
        + "\n".join(rows) + "\n</tbody>\n</table>\n</div>\n"
    )


def with_contents(body, sections):
    """A short, complete list of the 74 sections under the handbook title."""
    links = "".join(
        f'<li><a href="#{slugify(head)}">{html.escape(head.replace("`", ""))}</a></li>'
        for head in (text.split("\n", 1)[0][2:] for text in sections.values())
    )
    block = (
        f'\n<details class="contents" data-search-exclude data-pagefind-ignore>\n'
        f"<summary>All {len(sections)} sections</summary>\n"
        f'<ul class="section-list">{links}</ul>\n</details>\n'
    )
    title, rest = body.split("\n", 1)
    return title + "\n" + block + rest


def with_widgets(body):
    """Turn the comments that GitHub ignores into "try it" boxes, margin cards
    and recaps."""

    def box(found):
        check, done = found.group(1), found.group(2)
        data = (
            f' data-check="{html.escape(check)}" data-done="{html.escape(done)}"'
            if check
            else ""
        )
        return f'<div class="try"{data} markdown="1">\n\n{found.group(3)}\n\n</div>'

    def card(found):
        kind, title, text = (html.escape(part.strip()) for part in found.groups())
        return (
            f'<div class="page-margin" data-kind="{kind}" data-title="{title}" '
            f"hidden data-search-exclude data-pagefind-ignore>{text}</div>\n"
        )

    body = re.sub(
        r"<!-- try(?:: (.+?) \| (.+?))? -->\n((`{3,4})[a-z]*\n.*?\n\4)(?=\n)",
        box,
        body,
        flags=re.S,
    )
    body = re.sub(r"<!-- margin: (\w+) \| ([^|]+) \| (.+?) -->\n", card, body)
    return re.sub(r"^(\*\*In one line\.\*\* .*)$", r"\1\n{ .recap }", body, flags=re.M)


def inline(text):
    return re.sub(r"^<p>|</p>$", "", markdown.markdown(text.strip()))


def with_components(body, folder):
    """Turn marked blocks into components of the approved Econ101 kit.

    GitHub shows the same blocks as a list, a table or plain text. The shared
    renderer copies a data-econ-kit block as it is, so only kit markup goes in.
    """
    def kit(inner):
        return f"<div data-econ-kit>{inner}</div>"

    def quiz(m):
        question, *answers = [line for line in m[1].strip().split("\n") if line]
        out = ""
        for line in answers:
            answer, reply = line[2:].split(": ", 1)
            right = ' class="ok"' if reply.startswith("**Yes.**") else ""
            out += (f'<div><label><input type="radio" name="quiz"> {inline(answer)}</label>'
                    f"<p{right}>{inline(reply)}</p></div>")
        return kit(f'<fieldset class="quiz"><legend>{inline(question.strip("*"))}</legend>{out}</fieldset>')

    def pieces(m):
        out = ""
        for line in m[1].strip().split("\n")[2:]:
            piece, text = re.match(r"\| `(.+?)` \| (.+) \|$", line).groups()
            piece = html.escape(piece).replace("[ ]", "[\u00a0]")
            out += f'<button class="token" data-explain="{html.escape(text)}">{piece}</button>'
        return kit('<div class="work" data-walk><p class="lab">Select a piece to see what it does</p>'
                   f'<div class="tokens">{out}</div><p class="explain" aria-live="polite"></p></div>')

    def tabs(m):
        parts = re.split(r"(?m)^\*\*([^*\n]+)\*\*\n\n(?=1\. )", m[1].strip())[1:]
        names, texts = parts[::2], parts[1::2]
        assert len(names) == 2, names
        labels = "".join(
            f'<label><input type="radio" name="version" value="{v}"{" checked" if v == "a" else ""}>{name}</label>'
            for v, name in zip("ab", names))
        panels = "".join(f'<div class="p{v}">{markdown.markdown(text)}</div>' for v, text in zip("ab", texts))
        return kit(f'<div class="tabs"><fieldset><legend class="sr">Choose yours</legend>{labels}</fieldset>{panels}</div>')

    def versions(m):
        marked = set(map(int, m[1].split(",")))
        sides = re.findall(r"\*\*([^*\n]+)\*\*\n\n```text\n(.*?)\n```", m[2], re.S)
        out = ""
        for i, (label, text) in enumerate(sides):
            lines = [html.escape(line) for line in text.split("\n")]
            if i == 0:
                lines = [f'<mark class="was">{x}\n</mark>' if n in marked else x + "\n" for n, x in enumerate(lines)]
                text = "".join(lines).rstrip("\n")
            else:
                text = "\n".join(lines)
            out += f'<div><p class="lab">{label}</p><pre>{text}</pre></div>'
        question, answer = re.search(r"<summary>(.*?)</summary>\n\n(.*?)\n\n</details>", m[2], re.S).groups()
        return kit(f'<div class="wide two">{out}</div><details class="reveal"><summary>{question}</summary>'
                   f"<p>{inline(answer)}</p></details>")

    body = pairs.fill(body, folder)
    for name, build in (("quiz", quiz), ("pieces", pieces), ("tabs", tabs)):
        body = re.sub(rf"<!-- {name} -->\n(.*?)<!-- /{name} -->", build, body, flags=re.S)
    return re.sub(r"<!-- versions: ([\d,]+) -->\n(.*?)<!-- /versions -->", versions, body, flags=re.S)


def search_index(catalog, sections):
    keys = ("id", "path", "title", "kind", "summary", "aliases", "literals")
    handbook = [
        ["handbooks/beginner-handbook/#" + slugify(head), head]
        for head in (text.split("\n", 1)[0][2:] for text in sections.values())
    ]
    return {
        "items": [{k: i[k] for k in keys} for i in catalog["items"]],
        "sections": handbook,
        "paths": catalog["paths"],
    }


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)

    note = read(f"{S}/Markdown_First_Note.md")
    title, question, body, evidence, chart, task = [
        html.escape(line) for line in note.splitlines() if line
    ]
    result = (
        f'<p class="note-title">{title[2:]}</p><p class="note-label">{question[3:]}</p>'
        f'<p>{body}</p><p class="note-label">{evidence[3:]}</p>'
        f'<ul><li>{chart[2:]}</li><li>☐ {task[6:]}</li></ul>'
    )

    # hand-written site pages
    for name, dest in (("resources.md", "resources.md"), ("index.md", "index.md"), ("practice.md", "start-here/practice.md")):
        with open(os.path.join(HERE, "pages", name), encoding="utf-8") as f:
            write(dest, f.read().replace("{{SOURCE}}", html.escape(note)).replace("{{RESULT}}", result))

    catalog = load_catalog()
    sections = handbook_sections()
    titles = {i["path"]: i["title"] for i in catalog["items"]}

    # content pages copied from the repository folders
    for src, page in PAGES.items():
        url = page[:-len("index.md")] if page.endswith("index.md") else page[:-3] + "/"
        title, body = page_title(src) or titles.get(url), read(src)
        if page == "reference/quick-card.md":  # the site says that there is a PDF; the PDF itself does not
            body = re.sub(r"^# .*", lambda _: "# " + titles[url], body, count=1)
        body = demo_headings(body)
        if src in SECTIONED:
            body = demote(body, title if SECTIONED[src] else None)
        body = with_components(with_widgets(course_links(body, src, page)), os.path.dirname(src))
        if page == "handbooks/beginner-handbook.md":
            body = with_contents(body, sections)
        if page == "reference/index.md":
            body += finder_table(catalog)
        body = with_handbook(with_example(body), page, sections)
        body = open_details(body)
        body = link_named_files(body, page)
        body = add_after_first_heading(body, pdf_note(src, page))
        label = titles.get(url) or title  # the sidebar name
        head = f"---\ntitle: {json.dumps(label)}\n---\n\n" if label else ""
        root = "../" if "/" in page else ""
        footer = " · ".join(
            f"[{label}]({root}{dest})" for label, dest in (
                ("Learn", "learn/index.md"), ("Topics", "topics/index.md"),
                ("Reference", "reference/index.md"), ("Examples", "examples/index.md"))
        )
        if page == "deep.md":
            footer = "[Return to the editor](start-here/practice.md) · [Resources](resources.md)"
        section = "Getting Started" if page in {
            "start-here/organize.md", "start-here/instructions.md", "start-here/save.md"
        } else "Go Deeper" if page.startswith("handbooks/") or page == "deep.md" else (
            {"learn": "Learn", "topics": "Topics", "reference": "Reference", "examples": "Examples"}
            .get(page.split("/")[0], "Resources"))
        context = f'<p class="eyebrow">Markdown for Research Notes · {section}</p>\n\n'
        if page == "start-here/first-note.md":
            context += '<span id="my-first-markdown-note"></span>\n\n'
            body += """
## What I learned

A hash introduces a heading, double stars make **bold text**, a dash starts a list and backticks mark a filename like `notes.md`.

## My first task list

- [ ] Write one note
- [ ] Preview it
- [ ] Change one line
"""
        write(page, head + context + body + "\n---\n\n" + footer + "\n")

    # templates page, generated from the real template files
    parts = [
        "---\ntitle: Templates\n---\n",
        '<p class="eyebrow">Markdown for Research Notes · Resources</p>\n',
        "# Templates\n",
        "Copy a template, paste it into a new `.md` file or the [practice editor](start-here/practice.md), "
        "and replace the example text with your own.\n",
    ]
    for label, blurb, src in TEMPLATES:
        text = read(src).rstrip("\n") + "\n"
        pdf = os.path.basename(src)[:-3] + ".pdf"
        fence = fence_for(text)
        parts.append(f"## {label}\n")
        name = os.path.basename(src)
        parts.append(f'{blurb} <a href="../downloads/md/{name}" download>Download the .md file</a> · [PDF](downloads/{pdf})\n')
        parts.append(f"{fence}markdown\n{text}{fence}\n")
    parts.append("[More research templates](deep.md#find-a-research-task) · [Resources](resources.md)\n")
    write("templates.md", "\n".join(parts))

    # PDFs
    for pdf in discover_pdfs():
        dest = os.path.join(OUT, "downloads", os.path.basename(pdf))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(os.path.join(ROOT, pdf), dest)

    # starters for the practice editor, read from the same source files
    starters = [{"label": "Reading note", "text": note}]
    for label, _, src in TEMPLATES:
        starters.append({"label": f"Template: {label}", "text": read(src)})
    starters.extend([
        {"label": "AI instructions · instructions.md", "id": "brief", "text":
         "# Chart request\n\n## Question\nDo people live longer in richer countries?\n\n"
         "## Evidence to find\n- A scatter plot for 2007 with one point per country\n\n"
         "## Limits\n- Only the question is available. Do not invent results or infer causation.\n"},
        {"label": "Project overview · README.md", "id": "readme", "text":
         "# Seminar project\n\nRead `notes.md` for the question.\n\n"
         "## Before sharing\n- [ ] Check the chart year and source.\n"},
    ])
    write("assets/starters.json", json.dumps(starters, ensure_ascii=False, indent=1))

    write("assets/search.json", json.dumps(search_index(catalog, sections), ensure_ascii=False))

    # static assets
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(OUT, "assets"), dirs_exist_ok=True)
    print(f"Prepared {OUT}")


if __name__ == "__main__":
    sys.exit(main())
