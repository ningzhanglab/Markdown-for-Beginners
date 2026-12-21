// "Try it" boxes: a sample you can repair in place, with a live preview.
// Without scripts, or if the libraries do not load, the sample stays a code block.
(function () {
  "use strict";
  const boxes = Array.from(document.querySelectorAll("article .try"));
  if (!boxes.length) return;
  const load = (src) =>
    new Promise((resolve, reject) => {
      const s = document.createElement("script");
      s.src = src;
      s.onload = resolve;
      s.onerror = reject;
      document.head.append(s);
    });
  const escape = (raw) => {
    const span = document.createElement("span");
    span.textContent = raw;
    return span.innerHTML;
  };

  function render(source) {
    const renderer = new window.marked.Renderer();
    renderer.image = (_, title, alt) => escape(alt || "Image");
    renderer.html = (raw) => escape(raw);
    // Headings become styled lines, so samples never join the page outline.
    renderer.heading = (text, level) => `<div class="demo-h demo-h${level}">${text}</div>`;
    const html = window.marked.parse(source, { gfm: true, breaks: false, renderer });
    return window.DOMPurify.sanitize(html, { FORBID_TAGS: ["img", "iframe", "style", "form"] });
  }

  function build(box, number) {
    const code = box.querySelector("pre code");
    if (!code) return;
    const start = code.textContent.replace(/\n$/, "");
    const make = (tag, attrs, text) => {
      const el = document.createElement(tag);
      Object.entries(attrs).forEach(([k, v]) => el.setAttribute(k, v));
      if (text) el.textContent = text;
      return el;
    };
    const id = "try-" + number;
    const input = make("textarea", { id, spellcheck: "false", rows: String(Math.min(start.split("\n").length + 1, 12)) });
    input.value = start;
    const preview = make("div", { class: "try-preview", role: "region", "aria-label": "Preview" });
    const status = make("p", { class: "try-status", role: "status" });
    const reset = make("button", { type: "button" }, "Start over");
    const left = make("div", {});
    left.append(make("label", { for: id }, "Edit this"), input);
    const right = make("div", {});
    right.append(make("span", { class: "try-label" }, "You see"), preview);
    const grid = make("div", { class: "try-grid" });
    grid.append(left, right);
    const update = () => {
      preview.innerHTML = render(input.value);
      preview.querySelectorAll("a").forEach((a) => a.addEventListener("click", (e) => e.preventDefault()));
      const check = box.dataset.check;
      const fixed = !!check && input.value !== start && !!preview.querySelector(check);
      box.classList.toggle("fixed", fixed);
      status.textContent = fixed ? "✓ " + box.dataset.done : "";
    };
    input.addEventListener("input", update);
    reset.addEventListener("click", () => {
      input.value = start;
      update();
      input.focus();
    });
    box.textContent = "";
    box.append(grid, status, reset);
    update();
  }

  Promise.all([
    load("https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js"),
    load("https://cdn.jsdelivr.net/npm/dompurify@3.1.6/dist/purify.min.js"),
  ])
    .then(() => boxes.forEach(build))
    .catch(() => {}); // the code blocks stay readable
})();
