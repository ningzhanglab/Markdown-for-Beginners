---
hide: [toc, navigation]
---

<div class="course-home" markdown="1">

<p class="eyebrow">Markdown for Research Notes &nbsp; / &nbsp; Practice</p>

<span id="edit-a-reading-note"></span>

# Practice editor

**Reading note exercise.** You have a seminar tomorrow. Change **Reading note** to **Seminar note** on the first line. Keep the `#` and the space. Only the title should change.

<div class="spread" id="practice">
<div class="sheet">
<label class="eyebrow" for="source">Your Markdown</label>
<textarea id="source" spellcheck="false" rows="10">{{SOURCE}}</textarea>
</div>
<div class="sheet"><span class="eyebrow" id="viewlabel">Example preview</span>
<div id="preview">{{RESULT}}</div></div>
</div>
<div class="actions" id="tools" hidden>
<button type="button" class="primary" id="copy">Copy my Markdown</button>
<button type="button" id="save">Save a .md file</button>
<button type="button" id="reset">Reset example</button>
</div>
<p id="message" role="status">Select the source to copy it manually. The example above is readable without scripts.</p>

<div class="actions" id="examples" hidden><label for="starter">Try another example</label><select id="starter"></select></div>
<p id="example-guide" role="status"></p>

Copying only puts text on your clipboard. For the reading note, save it as `notes.md` in a new folder before leaving. **This page does not save drafts.** Use the teaching example here and keep confidential notes on your computer.

The preview handles headings, lists, task boxes, links, code, tables, strikethrough and math. It does not show images, footnotes, front matter, HTML or diagrams.

[How to save on Mac or Windows (opens a new tab)](save.md){ target="_blank" rel="noopener" } · [Open the original note](first-note.md)


## Three files you may meet in research

| Example | Read it like this | Change one thing |
|---|---|---|
| [Reading note](?example=note#practice) | The heading names the topic. A dash introduces evidence. | Rename the note and keep the year. |
| [AI instructions](?example=brief#practice) | The Limits section sets boundaries. An assistant must receive the text to use it. | Add `- Flag missing sources.` |
| [Project overview](?example=readme#practice) | Backticks identify a file. A box marks unfinished work. | Add a short description of your project. |

Use **Try another example** above to switch in place. Save your current work first. Coming from AI? Copy the question, evidence and limits into a fresh reading note, save as `notes.md` and [compare saved versions in GitHub](https://ningzhanglab.github.io/Github-for-Beginners/#step-5). If examples do not load, use the Limits example below.

## Read the note

The finished title is **Seminar note**. The question and both items stay in place. You can follow the rest without typing.

| Source | What to look for |
|---|---|
| `# Reading note` | One hash gives the note its title. Change the words after the space. |
| `## Question` | Two hashes mark a section. Its question is ordinary text. |
| `## Evidence to find` | This section lists what you still need, before you have results. |
| `- A chart for 2007` | A dash and a space start a list item. |
| `- [ ] Check the source and the unit of observation` | The empty box means “still to do”. Type `[x]` when done. Some previews show the brackets. |

<details markdown="1">
<summary>First time seeing “unit of observation”?</summary>

What does one point represent? Here each point will represent one country. Compare GDP per person and life expectancy at birth across countries. The question alone gives you no results about individuals or causation.

</details>

## Try it yourself

Change **2007** to **2002**. The note now requests a different chart. Restore **2007** before you save. A neat preview can still ask for the wrong evidence.

Coming from the AI lesson? Put your question under **Question** and list the evidence you need. Keep the limits in a separate section, for example:

```markdown
## Limits

- Use only the supplied question. No data have been shared.
- Plan one chart. Do not invent results or report a causal effect.
```

## If the title still shows a hash

Check that you are looking at the preview and have a space after `#`. If live preview is unavailable, compare `# Seminar note` with **Seminar note** here. Copy the source by hand and [save it](save.md) before reloading.

<details class="cheat" markdown="1">
<summary>Syntax reminder</summary>

Try `**bold**` for **bold**, `*italic*` for *italic*, `1. item` for a numbered step, `> quote` for a quotation and `[label](address)` for a link. Wrap filenames in backticks. Try `$x^2$` for math when the viewer supports it.

[Markdown cheat sheet](../reference/quick-card.md)

</details>

You can stop once your local copy opens with the new title and 2007.

[Install an editor of your own](../learn/start.md) · [What do these marks mean?](../learn/read-the-marks.md) · [Practice with solutions](exercises.md)

</div>
<script src="../../assets/javascripts/practice.js"></script>
