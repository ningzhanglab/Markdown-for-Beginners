"""Run after a strict build with Playwright Chromium installed."""
from functools import partial
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from shutil import which
from tempfile import TemporaryDirectory
from threading import Thread
from playwright.sync_api import sync_playwright, expect

folder = Path("website/_site")
shots = Path("website/previews")
shots.mkdir(exist_ok=True)
http = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(folder)))
Thread(target=http.serve_forever, daemon=True).start()
root = f"http://127.0.0.1:{http.server_port}/"
editor = root + "start-here/practice/"
note = Path("00_Start_Here/Markdown_First_Note.md").read_text()
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or which("google-chrome"))
    page = browser.new_page()
    page.goto(root)
    page.locator("article a.primary").click()
    expect(page).to_have_url(root + "learn/start/")
    page.goto(root)
    page.locator("article").get_by_role("link", name="Practice editor", exact=True).click()
    expect(page).to_have_url(editor)
    for width in [1440, 390, 320, 720]:
        page.set_viewport_size({"width": width, "height": 900})
        for name, path in [("home", ""), ("lesson", "start-here/practice/"), ("deep", "deep/"), ("resources", "resources/")]:
            page.goto(root + path)
            if name == "home":
                expect(page.locator("article a.primary")).to_be_in_viewport()
            if name == "lesson":
                expect(page.locator("#source")).to_have_value(note)
                expect(page.locator("#starter option")).to_have_count(9)
            if width in [390, 1440]:
                page.screenshot(path=shots / f"{name}-{width}.png", full_page=True)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (width, path)
    for file in sorted(folder.rglob("index.html")):
        page.goto(root + str(file.parent.relative_to(folder)) + "/")
        assert page.locator("article").count() == 1, file
    page.goto(root + "deep/")
    ids = page.locator('article a[href*="beginner-handbook/#"]').evaluate_all("els=>els.map(e=>e.hash.slice(1))")
    page.goto(root + "handbooks/beginner-handbook/")
    assert len(set(ids)) == 74, ids
    missing = page.evaluate("ids => ids.filter(id=>!document.getElementById(id))", ids)
    assert not missing, missing
    page = browser.new_page(color_scheme="dark", viewport={"width":1440,"height":900})
    page.goto(editor)
    source = page.locator("#source")
    edited = note.replace("Reading note", "Seminar note")
    source.focus()
    page.keyboard.press("Tab")
    expect(page.locator("#copy")).to_be_focused()
    source.fill(edited)
    expect(page.locator("#viewlabel")).to_have_text("Live preview")
    expect(page.locator("#preview h1")).to_have_text("Seminar note")
    source.fill(edited.replace("2007", "2002"))
    expect(page.locator("#preview")).to_contain_text("2002")
    source.fill(edited)
    expect(page.locator("#preview")).to_contain_text("2007")
    page.screenshot(path=shots / "edited-dark.png", full_page=True)
    assert page.locator("article a[href*='save/']").first.evaluate(
        "a => getComputedStyle(a).color") == "rgb(141, 192, 242)"  # course blue on dark
    page.context.grant_permissions(["clipboard-write", "clipboard-read"])
    page.click("#copy")
    expect(page.locator("#message")).to_contain_text("Copied to the clipboard")
    assert page.evaluate("navigator.clipboard.readText()") == edited
    page.on("dialog", lambda d: d.dismiss())
    page.select_option("#starter", "2")
    expect(source).to_have_value(edited)
    page.evaluate("Object.defineProperty(navigator,'clipboard',{value:undefined})")
    page.click("#copy")
    expect(page.locator("#message")).to_contain_text("Text selected")
    page.evaluate("window.showSaveFilePicker = undefined")
    with page.expect_download() as event:
        page.click("#save")
    assert event.value.suggested_filename == "notes.md"
    assert event.value.path().read_text() == edited
    source.fill("![sample](https://example.org/a.png)\n\n$x^2$")
    assert page.locator("#preview img").count() == 0
    expect(page.locator("#preview .katex")).to_have_count(1)
    for scripts in [False, True]:
        offline = browser.new_page(java_script_enabled=scripts)
        offline.route("https://**/*", lambda route: route.abort())
        offline.goto(editor)
        expect(offline.locator("#source")).to_have_value(note)
        expect(offline.locator("#preview")).to_contain_text("A chart for 2007")
        offline.locator("#source").fill(edited)
        expect(offline.locator("#source")).to_have_value(edited)
    delayed = browser.new_page()
    delayed.route("**/starters.json", lambda route: waiting.append(route))
    waiting = []
    with delayed.expect_request("**/starters.json"):
        delayed.goto(editor, wait_until="domcontentloaded")
    delayed.locator("#source").fill(edited)
    waiting[0].continue_()
    expect(delayed.locator("#starter option")).to_have_count(9)
    expect(delayed.locator("#source")).to_have_value(edited)
    delayed.on("dialog", lambda d: d.accept())
    delayed.select_option("#starter", "2")
    expect(delayed.locator("#source")).to_have_value(
        Path("03_Markdown_Templates/Markdown_Template_02_Research_Notes.md").read_text())
    for key, name in [("brief", "instructions.md"), ("readme", "README.md")]:
        example = browser.new_page()
        example.goto(editor + "?example=" + key)
        expect(example.locator("#example-guide")).to_contain_text(name)
        example.evaluate("window.showSaveFilePicker = undefined")
        with example.expect_download() as download:
            example.click("#save")
        assert download.value.suggested_filename == name
        example.close()

    # search keeps symbols and finds the named answers
    page = browser.new_page(viewport={"width": 1280, "height": 850})
    page.goto(root + "start-here/glossary/")
    box = page.locator("econ-reader input#q")
    for query, path in [
        ("#", "topics/headings/"), ("[]()", "topics/links/"), ("```", "topics/code/"),
        ("pipe", "topics/tables/"), ("line break", "topics/paragraphs-and-line-breaks/"),
        ("broken image", "topics/paths-and-images/"), ("table not working", "topics/tables/"),
        ("#Title", "start-here/troubleshooting/#my-heading-shows-results-instead-of-a-heading"),
    ]:
        box.fill(query)
        expect(page.locator("econ-reader .results a").first).to_have_attribute("href", root + path)
    box.fill("overwrite")  # only in body text
    expect(page.locator("econ-reader .results a").first).to_be_visible()
    box.fill("qqqzz")
    expect(page.locator("econ-reader .results")).to_contain_text("No match")
    box.fill("pipe")
    box.press("ArrowDown")
    page.keyboard.press("Enter")
    expect(page).to_have_url(root + "topics/tables/")
    expect(page.locator("article h3").first).to_contain_text("17. Tables")

    # previous and next follow the path in the catalog
    page = browser.new_page(viewport={"width": 1280, "height": 850})
    page.goto(editor)
    assert page.locator("#source").bounding_box()["y"] < 600
    page.goto(root + "learn/start/")
    for path in ["learn/read-the-marks/", "learn/fix-the-page/"]:
        page.locator("econ-reader #next a").last.click()
        expect(page).to_have_url(root + path)

    # reset asks before discarding
    page.goto(editor)
    page.fill("#source", "changed")
    page.once("dialog", lambda d: d.dismiss())
    page.click("#reset")
    expect(page.locator("#source")).to_have_value("changed")
    page.once("dialog", lambda d: d.accept())
    page.click("#reset")
    expect(page.locator("#source")).to_have_value(note)

    # reference filter, printed pages and pages without scripts
    page.goto(root + "reference/")
    page.fill("#finder-q", "pipe")
    expect(page.locator("#finder tbody tr:visible")).to_have_count(1)
    page.emulate_media(media="print")
    expect(page.locator("#finder-q")).to_be_hidden()
    page.goto(root + "topics/tables/")
    expect(page.get_by_text("Count the header cells")).to_be_visible()
    plain = browser.new_page(java_script_enabled=False)
    plain.goto(root + "reference/")
    expect(plain.locator("#finder tbody tr").first).to_be_visible()
    plain.goto(root + "topics/tables/")
    expect(plain.locator("article")).to_contain_text("Put a row of dashes")
    plain.goto(root + "handbooks/beginner-handbook/")
    plain.locator("details.contents summary").click()
    expect(plain.locator("details.contents li")).to_have_count(74)

    # every "try it" box can be repaired, and starting over restores it
    page = browser.new_page(viewport={"width": 1280, "height": 850})
    for path, repaired in [
        ("learn/headings/", "# Reading note"),
        ("topics/tables/", "| a | b |\n|---|---|\n| 1 | 2 |"),
        ("topics/code/", "```python\nx\n```\n\nThis sentence is not code."),
    ]:
        page.goto(root + path)
        box = page.locator("article .try").first
        broken = box.locator("textarea").input_value()
        expect(box.locator(".try-status")).to_be_empty()
        box.locator("textarea").fill(repaired)
        expect(box.locator(".try-status")).to_contain_text("✓")
        box.get_by_role("button", name="Start over").click()
        expect(box.locator("textarea")).to_have_value(broken)
        expect(box.locator(".try-status")).to_be_empty()
        expect(page.locator("article h1")).to_have_count(1)
    page.goto(root + "learn/headings/")
    expect(page.locator("econ-reader #notes")).to_contain_text("More # makes a bigger title")
    expect(page.locator("econ-reader #notes .m-views")).to_have_count(0)
    text = page.locator("article p:visible").first.bounding_box()
    pager = page.locator("econ-reader #next").bounding_box()
    assert abs(pager["x"] - text["x"]) < 2 and pager["width"] <= 662, (text, pager)
    plain = browser.new_page(java_script_enabled=False)
    plain.goto(root + "learn/headings/")
    expect(plain.locator("article .try pre")).to_contain_text("#Reading note")

    # body text, fold-outs and code comments stay readable in both themes
    ratio = """el => {
      const rgb = c => c.match(/[\\d.]+/g).map(Number);
      const lum = c => c.slice(0, 3).map(v => v / 255).map(v => v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4)
        .reduce((sum, v, i) => sum + v * [.2126, .7152, .0722][i], 0);
      let back = el, bg;
      do { bg = rgb(getComputedStyle(back).backgroundColor); back = back.parentElement; }
      while (back && bg[3] === 0);
      if (bg[3] === 0) bg = [255, 255, 255];
      const [a, b] = [lum(rgb(getComputedStyle(el).color)), lum(bg)].sort((x, y) => y - x);
      return (a + .05) / (b + .05);
    }"""
    for scheme in ["light", "dark"]:
        page = browser.new_page(color_scheme=scheme)
        page.goto(root + "learn/headings/")
        page.locator("article summary").first.click()
        page.wait_for_timeout(500)
        for selector in ["article p", "article summary", "article details p", "article details code .gu",
                         "article details code .c, article details code .gh, article details code"]:
            for found in page.locator(selector).all()[:3]:
                assert found.evaluate(ratio) >= 4.5, (scheme, selector, found.evaluate(ratio))

    # no page scrolls sideways at the checked widths
    paths = [str(f.parent.relative_to(folder)) for f in folder.rglob("index.html")]
    page = browser.new_page()
    for width in [320, 390, 768, 1024, 1150, 1440]:
        page.set_viewport_size({"width": width, "height": 850})
        for path in paths:
            page.goto(root + ("" if path == "." else path + "/"))
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (width, path)
    for width in [390, 1440]:
        page.set_viewport_size({"width": width, "height": 850})
        for name, path in [("topic", "topics/tables/"), ("reference", "reference/"), ("learn", "learn/"),
                           ("example", "examples/reading-card/"), ("handbook", "handbooks/beginner-handbook/")]:
            page.goto(root + path)
            page.wait_for_timeout(500)
            page.screenshot(path=shots / f"{name}-{width}.png")

    # the same build under a sub-folder, with nothing from econ101.net
    with TemporaryDirectory() as tmp:
        (Path(tmp) / "markdown").symlink_to(folder.resolve())
        sub = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=tmp))
        Thread(target=sub.serve_forever, daemon=True).start()
        prefix = f"http://127.0.0.1:{sub.server_port}/markdown/"
        page = browser.new_page()
        failed = []
        page.on("response", lambda r: failed.append(r.url) if r.status >= 400 and r.url.startswith(prefix) else None)
        page.route("https://econ101.net/**", lambda route: route.abort())
        page.goto(prefix + "topics/tables/")
        page.locator("econ-reader input#q").fill("pipe")
        expect(page.locator("econ-reader .results a").first).to_have_attribute("href", prefix + "topics/tables/")
        page.goto(prefix + "examples/project-readme/")
        with page.expect_download() as got:
            page.get_by_role("link", name="Download readme-blank.md").click()
        assert got.value.path().read_text() == Path("07_Examples/files/readme-blank.md").read_text()
        assert not failed, failed
        sub.shutdown()

    browser.close()
http.shutdown()
