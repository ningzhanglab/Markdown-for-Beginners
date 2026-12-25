"""Make Markdown_Quick_Card.pdf from Markdown_Quick_Card.md: what you type beside what you see.

Run from the repository root: python build/make_quick_card.py PATH-TO/chrome
Needs: pip install -r website/requirements.txt, and any Chrome or Chromium. The logo
and fonts come from the design archive in design-system/.
"""
import base64, html, re, subprocess, sys, tempfile, zipfile
from pathlib import Path

ROOT, CHROME = Path(__file__).resolve().parent.parent, sys.argv[1]
sys.path.insert(0, str(ROOT / "website"))
import pairs

KIT = zipfile.Path(ROOT / "design-system/econ101.zip", "design-system/")
OUT = ROOT / "06_Reference/Markdown_Quick_Card.pdf"
text = (ROOT / "06_Reference/Markdown_Quick_Card.md").read_text(encoding="utf-8")
pairs.check(text)
data = lambda f: base64.b64encode((KIT / f).read_bytes()).decode()

held = []
def hold(m):
    held.append(f'<pre class="type">{html.escape(m[2].rstrip())}</pre><div class="see">{pairs.render(m[2])}</div>')
    return f"HELD{len(held) - 1}"

def row(label, example):
    return f'<section class="row"><div class="label">{label}</div>{held[int(example)]}</section>'

def section(name):
    """An example is one row. In the repair part, the title and the repair share the label."""
    body = parts[name]
    if re.fullmatch(r"HELD\d+", body):
        return row(f"<b>{name}</b>", body[4:])
    if name == "When it goes wrong":
        out = ""
        for part in body.split("\n# ")[0:]:
            title, rest = part.lstrip("# ").split("\n", 1)
            m = re.match(r"\s*(.*?)\s*HELD(\d+)\s*$", rest, re.S)
            out += row(f"<b>{title}</b>{pairs.render(m[1])}", m[2]) if m else f'<section><h2>{title}</h2>{pairs.render(rest)}</section>'
        return out
    kind = ' class="inline"' if name == "Inside a sentence" else ""
    return f"<section{kind}><h2>{name}</h2>{pairs.render(body)}</section>"

# Hold the examples first: a "## " inside one is not a section of the sheet.
first, *rest = pairs.PAIR.sub(hold, text).split("\n## ")
parts = {p.split("\n", 1)[0].strip(): p.split("\n", 1)[1].replace("\n### ", "\n# ").strip() for p in rest}
intro = pairs.render(first.split("\n", 1)[1].strip())
back = ["When it goes wrong", "Where is my file?", "Before you share", "A whole note"]
front = [name for name in parts if name not in back]

logo = (KIT / "logo/econ101-logo.svg").read_text(encoding="utf-8")
face = lambda n, f: f"@font-face{{font-family:{n};font-weight:200 900;src:url(data:font/woff2;base64,{data('fonts/' + f)})}}"
css = face("I", "inter-latin-wght-normal.woff2") + face("M", "jetbrains-mono-latin-wght-normal.woff2") + face("S", "source-serif-4-latin-wght-normal.woff2") + """
@page{size:210mm 297mm;margin:0}*{box-sizing:border-box;margin:0}body{font:9pt/1.4 I;color:#15202b}
/* Letter paper is 279 mm high, so the text must end above that to print there too. */
.page{width:210mm;height:276mm;padding:9mm 13mm 0;overflow:hidden}.page+.page{break-before:page}
header{display:flex;align-items:center;gap:5mm;border-bottom:1.2pt solid #15202b;padding-bottom:2mm}header svg{height:7.5mm;width:auto}h1{font:600 16pt/1.1 S}header span{margin-left:auto;color:#46545f}
.intro{margin:1.6mm 0}section{border-top:.6pt solid #c5ced6;padding:1.5mm 0 1.7mm;break-inside:avoid}section:first-of-type{border-top:0}
h2{font:650 9.6pt/1.4 I;margin-bottom:.8mm}
.heads,.row{display:grid;grid-template-columns:42mm 68mm 1fr;gap:0 5mm}.heads{font-weight:650;color:#17558f;border-bottom:1pt solid #15202b;padding-bottom:.8mm}.heads+section{border-top:0}section+.heads{margin-top:3mm}
.label p{margin-top:.7mm;color:#46545f}.label b{font-weight:650}
code,pre{font:8.5pt/1.42 M;font-variant-ligatures:none}pre{white-space:pre-wrap;background:#f3f5f6;padding:1.2mm 2.2mm}
.type{align-self:start}
table{border-collapse:collapse}th{text-align:left;font-weight:600;color:#46545f}th,td{padding:.45mm 5mm .45mm 0;vertical-align:top}.page>section:not(.wrong)>table{width:100%}
.inline h2,.inline thead{display:none}.inline td{width:auto;padding-right:0}.inline td:nth-child(1){width:47mm;font-weight:650}.inline td:nth-child(2){width:73mm;padding-left:2.2mm}
[align=right]{text-align:right}a{color:#17558f;text-decoration:underline}
.see{font:9.8pt/1.4 S}.see h3{font:650 15pt/1.2 S;margin-bottom:1.2mm}.see h4{font:650 11.5pt/1.25 S;margin-bottom:.8mm}
.see p{margin-bottom:1.3mm}.see :last-child{margin-bottom:0}.see ul,.see ol{padding-left:5mm}.see li:has(input){list-style:none;margin-left:-5mm}.see input{margin:0 1.2mm 0 0;vertical-align:-.4mm}
.see blockquote{border-left:1.6pt solid #17558f;padding-left:3mm;color:#46545f;margin-bottom:1.3mm}.see table{font:9pt/1.35 I}.see th,.see td{border-bottom:.5pt solid #c5ced6;padding:.6mm 6mm .6mm 0}.see img{height:19mm;width:auto;display:block}
.see hr{border:0;border-top:.8pt solid #46545f;margin:1.3mm 0}
"""
heads = '<div class="heads"><span>I want</span><span>You type</span><span>You see</span></div>'
top = lambda note: f'<header>{logo}<h1>Markdown cheat sheet</h1><span>{note}</span></header>'
page = (
    f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Markdown cheat sheet</title><style>{css}</style><body>'
    f'<div class="page">{top("1 · Write")}<div class="intro">{intro}</div>{heads}{"".join(map(section, front))}</div>'
    f'<div class="page">{top("2 · Repair")}<div class="intro"></div>{heads.replace("I want", "What goes wrong")}'
    f'{"".join(map(section, back[:3]))}{heads.replace("I want", "Everything together")}{section(back[3])}</div></body></html>'
)
with tempfile.TemporaryDirectory() as tmp:
    f = Path(tmp) / "sheet.html"
    f.write_text(page, encoding="utf-8")
    if len(sys.argv) > 2:  # keep the page to look at it
        Path(sys.argv[2]).write_text(page, encoding="utf-8")
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={OUT}", f.as_uri()], check=True, capture_output=True)
