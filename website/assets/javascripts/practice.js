// Live Markdown practice editor. Everything runs in the browser.
// Libraries are loaded from a pinned CDN version only on this page.
(function () {
  var source = document.getElementById("source");
  if (!source) return;

  var preview = document.getElementById("preview");
  var starter = document.getElementById("starter");
  var copyBtn = document.getElementById("copy");
  var base = new URL("../", document.currentScript.src);

  function load(src) {
    return new Promise(function (resolve, reject) {
      var s = document.createElement("script");
      s.src = src; s.onload = resolve; s.onerror = reject;
      document.head.appendChild(s);
    });
  }

  // Keep $...$ math out of the Markdown parser (underscores would become italics),
  // then put it back as KaTeX output.
  function render(md) {
    var math = [];
    function stash(display) {
      return function (_, tex) {
        var html;
        try { html = window.katex.renderToString(tex, { displayMode: display, throwOnError: false }); }
        catch (e) { html = "<code>" + escapeText(tex) + "</code>"; }
        math.push(html);
        return "MATHSLOT" + (math.length - 1) + "ENDSLOT";
      };
    }
    // Skip fenced code blocks and inline code when looking for math.
    var parts = md.split(/(```[\s\S]*?```|`[^`\n]*`)/g);
    for (var i = 0; i < parts.length; i += 2) {
      parts[i] = parts[i]
        .replace(/\$\$([\s\S]+?)\$\$/g, stash(true))
        .replace(/\$([^\s$](?:[^$\n]*?[^\s$])?)\$(?!\d)/g, stash(false));
    }
    var renderer = new window.marked.Renderer();
    renderer.image = function (_, title, alt) { return escapeText(alt || "Image"); };
    renderer.html = function (raw) { return escapeText(raw); };
    var html = window.marked.parse(parts.join(""), { gfm: true, breaks: false, renderer: renderer });
    html = html.replace(/MATHSLOT(\d+)ENDSLOT/g, function (_, n) { return math[+n] || _; });
    return window.DOMPurify.sanitize(html, { FORBID_TAGS: ["img", "video", "audio", "source", "iframe", "style", "form"] });
  }

  function escapeText(raw) {
    var span = document.createElement("span");
    span.textContent = raw;
    return span.innerHTML;
  }

  const status = document.getElementById("message");
  const label = document.getElementById("viewlabel");
  const initial = source.defaultValue;
  let baseline = initial;
  let current = 0;
  let ready = false;
  const dirty = () => source.value !== baseline;

  // The source is already in the HTML. Late requests never write to it.
  document.getElementById("tools").hidden = false;
  status.textContent = "Copy or save your note before leaving.";
  function update() {
    if (ready) {
      try {
        preview.innerHTML = render(source.value);
        label.textContent = "Live preview";
        return;
      } catch (_) {
        status.textContent = "Live preview unavailable. Your text is still here.";
      }
    }
    if (source.value !== initial) {
      label.textContent = "Text only · preview unavailable";
      preview.textContent = source.value;
    } else if (label.textContent.startsWith("Text only")) {
      preview.textContent = source.value;
    }
  }
  source.addEventListener("input", update);
  window.addEventListener("beforeunload", function (event) {
    if (!dirty()) return;
    event.preventDefault();
    event.returnValue = true;
  });
  fetch(new URL("starters.json", base)).then(r => r.json()).then(starters => {
    if (starters[0].text !== initial) throw Error("Example mismatch");
    starters.forEach((item, i) => {
      const option = new Option(item.label, i);
      option.dataset.kind = item.id || "note";
      starter.add(option);
    });
    document.getElementById("examples").hidden = false;
    const requested = new URLSearchParams(location.search).get("example");
    const guide = document.getElementById("example-guide");
    function showExample(index) {
      current = index;
      starter.value = String(index);
      baseline = starters[index].text;
      source.value = baseline;
      guide.textContent = starters[index].id === "brief"
        ? "Find Limits. Keep 2007 and add one instruction about missing evidence. Save as instructions.md."
        : starters[index].id === "readme"
        ? "Backticks mark a filename. Change the project title. Save as README.md."
        : "Read the selected example. Switch back to Reading note for the title exercise.";
      update();
    }
    const index = starters.findIndex(item => item.id === requested);
    if (index > 0 && !dirty()) showExample(index);
    starter.addEventListener("change", function () {
      if (dirty() && !window.confirm("Replace your edits? Cancel to save a copy first.")) {
        starter.value = current;
        return;
      }
      showExample(Number(starter.value));
      status.textContent = "Example loaded. Save your edits before leaving.";
    });
  }).catch(() => { status.textContent = "Other examples unavailable. You can still save this note."; });

  Promise.all([
    load("https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js"),
    load("https://cdn.jsdelivr.net/npm/dompurify@3.1.6/dist/purify.min.js")
  ]).then(() => { ready = true; update(); }).catch(() => {
    status.textContent = "Live preview unavailable. Compare the example and save your text before reloading.";
  });

  document.getElementById("reset").addEventListener("click", function () {
    if (dirty() && !window.confirm("Discard your edits and restore the example?")) return;
    source.value = baseline;
    update();
    status.textContent = "Example restored.";
  });

  function filename() {
    return {"brief": "instructions.md", "readme": "README.md"}[starter.selectedOptions[0]?.dataset.kind] || "notes.md";
  }

  copyBtn.addEventListener("click", async function () {
    try {
      await navigator.clipboard.writeText(source.value);
      status.textContent = "Copied to the clipboard. Paste into a text editor and save as " + filename() + ".";
    } catch (_) {
      source.focus();
      source.select();
      status.textContent = "Text selected. Press Command+C or Ctrl+C, or use your device’s Copy command.";
    }
  });

  document.getElementById("save").addEventListener("click", async function () {
    const file = new Blob([source.value], {type: "text/markdown;charset=utf-8"});
    try {
      if (window.showSaveFilePicker) {
        const handle = await window.showSaveFilePicker({suggestedName: filename()});
        const writer = await handle.createWritable();
        await writer.write(file);
        await writer.close();
        baseline = await file.text();
        status.textContent = "Saved. Reopen your file to check the title and year.";
      } else {
        const link = document.createElement("a");
        link.href = URL.createObjectURL(file);
        link.download = filename();
        link.click();
        setTimeout(() => URL.revokeObjectURL(link.href), 30000);
        status.textContent = "Check your downloads. Reopen the new copy before closing this page.";
      }
    } catch (error) {
      status.textContent = error.name === "AbortError" ? "Save cancelled. Your note is still here." :
        "Could not save. Copy your text into a plain-text editor instead.";
    }
  });
})();
