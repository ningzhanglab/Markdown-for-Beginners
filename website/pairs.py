"""The "You type / You see" examples of the lessons and the cheat sheet.

Each example is a code block followed by the same text between <!-- see --> and
<!-- /see -->, so GitHub shows both. The website and the PDF make the right side
from the left side with a CommonMark converter, so the two cannot disagree.
"""
import base64
import html
import re
from pathlib import Path

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
PAIR = re.compile(r"^(`{3,})markdown\n((?:(?!\1)[^\n]*\n)+)\1\n\n<!-- see -->\n\n(.*?)\n\n<!-- /see -->$", re.S | re.M)

SIDES = re.compile(r"<!-- sides -->\n(.*?)<!-- /sides -->", re.S)
LINES = re.compile(r"<!-- lines: (.+?) -->\n```markdown\n(.*?)\n```\n\n(.*?)<!-- /lines -->", re.S)


def render(source, folder="06_Reference"):
    """What the page shows. Titles become h3 and h4: a page keeps its own h1 and h2."""
    text = MarkdownIt("commonmark").enable(["table", "strikethrough"]).render(source)
    text = re.sub(r"<(/?)h([12])>", lambda m: f"<{m[1]}h{int(m[2]) + 2}>", text)
    text = text.replace("<li>[ ] ", '<li><input type="checkbox" disabled> ')
    text = text.replace("<li>[x] ", '<li><input type="checkbox" disabled checked> ')
    text = re.sub(r' class="language-\w+"', "", text)
    text = re.sub(r' style="text-align:(\w+)"', r' align="\1"', text)
    known = "h3 h4 p strong em code pre ul ol li blockquote table thead tbody tr th td a img hr input br s".split()
    text = re.sub(r"</?([a-z][a-z0-9]*)[^>]*>", lambda m: m[0] if m[1] in known else "", text)  # GitHub drops these too

    def picture(m):
        data = base64.b64encode((ROOT / folder / m[1]).read_bytes()).decode()
        return f'src="data:image/png;base64,{data}"'

    return re.sub(r'src="(?!data:|http)([^"]+)"', picture, text).strip()


def check(text):
    """Both halves of every example must be the same text."""
    pairs = PAIR.findall(text)
    assert len(pairs) == text.count("<!-- see -->") > 0
    for _, source, seen in pairs:
        assert source == seen + "\n", source
    return len(pairs)


def shown(source, folder):
    return render(source, folder).replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")


def component(m, folder):
    """The kit's two columns."""
    return (
        '<div data-econ-kit><div class="wide two">'
        f'<div><p class="lab">You type</p><pre>{html.escape(m[2].rstrip())}</pre></div>'
        f'<div><p class="lab">You see</p><div>{shown(m[2], folder)}</div></div></div></div>'
    )


def sides(m, folder):
    """The same note in two programs, in the kit's two columns."""
    parts = re.split(r"(?m)^\*\*([^*\n]+)\*\*$", m[1].strip())[1:]
    assert len(parts) == 4, parts
    out = "".join(f'<div><p class="lab">{html.escape(label)}</p><div>{shown(text.strip(), folder)}</div></div>'
                  for label, text in zip(parts[::2], parts[1::2]))
    return f'<div data-econ-kit><div class="wide two">{out}</div></div>'


def written_out(m):
    """A list as paragraphs with its numbers or bullets. Boxes need no bullet."""
    items = [item.strip() for item in re.findall(r"<li>(.*?)</li>", m[2], re.S)]
    marks = [f"{n}. " if m[1] == "o" else "" if item.startswith("<input") else "• " for n, item in enumerate(items, 1)]
    return "".join(f"<p>{mark}{item}</p>" for mark, item in zip(marks, items))


def lines(m, folder):
    """The kit's Watch component: a note, one part at a time.

    The table names each part of the note, in order. A note with several main
    titles is split at the titles, any other note at the empty lines. The kit removes bullets and
    numbers inside this component, so they are written out here.
    """
    title, source, table = m[1], m[2], m[3]
    parts = re.split(r"\n\n(?=# )" if source.count("\n# ") > 1 else r"\n\n", source)
    rows = [re.match(r"\| (.+?) \| (.+) \|$", row).groups() for row in table.strip().split("\n")[2:]]
    assert len(parts) == len(rows), (len(parts), len(rows))
    buttons = "".join(f'<button type="button">{html.escape(part)}</button>' for part in parts)
    steps = ""
    for i, (part, (name, text)) in enumerate(zip(parts, rows)):
        seen = shown(part, folder)
        seen = re.sub(r"<([ou])l>(.*?)</\1l>", written_out, seen, flags=re.S)
        note = MarkdownIt("commonmark").renderInline(f"**{name}.** {text}")
        steps += f'<li data-line="{i}"><p>{note}</p>{seen}</li>'
    return (
        f'<div data-econ-kit><div class="play" data-watch><div class="hd"><p class="kind">Watch</p><b>{html.escape(title)}</b></div>'
        f'<div class="bd"><div class="duo"><div class="codeb">{buttons}</div><ol class="stack">{steps}</ol></div>'
        '<p class="sr" aria-live="polite"></p><div class="btns needjs"><button type="button" class="btn">Back</button>'
        '<button type="button" class="btn main">Next part</button><div class="dots" aria-hidden="true"></div></div></div></div></div>'
    )


def fill(body, folder):
    """Turn every marked block of a page into a component."""
    for pattern, build in ((LINES, lines), (SIDES, sides), (PAIR, component)):
        body = pattern.sub(lambda m, build=build: build(m, folder), body)
    return body
