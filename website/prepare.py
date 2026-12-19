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

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, "_docs")

H = "01_Markdown_Handbooks"
C = "02_Markdown_Cheat_Sheets"
T = "03_Markdown_Templates"
S = "00_Start_Here"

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
    for folder in (S, H, C, T):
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
        path = os.path.normpath(os.path.join(os.path.dirname(src), m[1]))
        dest = PAGES.get(path)
        if path.endswith(".pdf"):
            dest = "downloads/" + os.path.basename(path)
        if not dest:
            return m[0]
        return "](" + os.path.relpath(dest, os.path.dirname(page) or ".") + re.sub("-+", "-", m[2]) + ")"

    if page in ("deep.md", "start-here/save.md", "start-here/organize.md", "start-here/instructions.md"):
        body = re.sub(r"\]\(([^()#]+?\.(?:md|pdf))(#[^)]*|)\)", target, body)
    return body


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

    # content pages copied from the repository folders
    for src, page in PAGES.items():
        title, body = page_title(src), read(src)
        body = course_links(body, src, page)
        body = open_details(body)
        body = link_named_files(body, page)
        body = add_after_first_heading(body, pdf_note(src, page))
        head = f'---\ntitle: "{title}"\n---\n\n' if title else ""
        root = "../" if "/" in page else ""
        footer = f"[Getting Started]({root}start-here/practice.md) · [Go Deeper]({root}deep.md) · [Resources]({root}resources.md)"
        if page == "deep.md":
            footer = "[Return to the editor](start-here/practice.md) · [Resources](resources.md)"
        section = "Getting Started" if page in {
            "start-here/organize.md", "start-here/instructions.md", "start-here/save.md"
        } else "Go Deeper" if page.startswith("handbooks/") or page == "deep.md" else "Resources"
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
        parts.append(f"{blurb} [Download the `.md` file](https://raw.githubusercontent.com/ningzhanglab/Markdown-for-Beginners/main/{src}) · [PDF](downloads/{pdf})\n")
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

    # static assets
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(OUT, "assets"), dirs_exist_ok=True)
    print(f"Prepared {OUT}")


if __name__ == "__main__":
    sys.exit(main())
