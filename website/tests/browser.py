"""Run after a strict build with Playwright Chromium installed."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from shutil import which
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
    browser = pw.chromium.launch(executable_path=which("google-chrome"))
    page = browser.new_page()
    page.goto(root)
    page.locator("article a.primary").click()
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
        "a => getComputedStyle(a).color") == "rgb(138, 219, 198)"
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

    browser.close()
http.shutdown()
