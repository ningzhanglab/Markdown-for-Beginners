# How do I turn my note into Word or PDF?

**Short answer:** For a short note, copy the preview into Word. For a longer text with formulas or references, use **Quarto**, a free program that makes Word and PDF files from Markdown.

*The paper and its source are made up.*

You do not need this page for everyday notes.

## Which way is right for me?

| You have | Use |
| --- | --- |
| A short note, once | Copy the preview and paste it into Word |
| A note that must become a Word file again and again | Quarto |
| Formulas, footnotes, a reference list | Quarto |
| A paper with exact layout, or a journal template | LaTeX, or the journal’s Word file |
| Co-authors who use tracked changes | Turn it into Word **once**, then work only in Word |

Once others edit the Word file, their changes do not come back into your Markdown. Decide which file is the main one.

## The quick way: copy and paste

1. Open the preview of your note.
2. Select the text **in the preview** and copy it.
3. Paste it into Word.
4. Check headings, tables and pictures.

If you copy from the source, you may get the marks as well.

## The careful way: Quarto

### Step 1. Install it

Go to the [Quarto website](https://quarto.org/docs/get-started/), download the version for your computer and follow the steps. *If you use a recent RStudio, it is already inside. Open your note in RStudio and continue there.*

### Step 2. Make a Word file

1. Open your notes folder in VS Code.
2. Choose **Terminal → New Terminal**. A box opens at the bottom.
3. Type this line and press Enter:

```text
quarto render notes.md --to docx
```

**You should see** `Output created: notes.docx`. The new file is in the same folder. Your note has not changed.

### Step 3. Make a PDF

```text
quarto render notes.md --to typst
```

**You should see** `Output created: notes.pdf`. *Typst* is a layout program that comes with Quarto, so you have nothing more to install.

### Step 4. Look at every page

Check tables, pictures and line breaks. A converter can finish without a warning and still leave something out.

## Formulas and footnotes

```markdown
We estimate $w = a + b t$.

The sample has 246 workers.[^1]

[^1]: We left out 21 without a wage.
```

Both work in Word and PDF files made with Quarto. The preview in VS Code may not show the footnote correctly. Look at the finished file instead.

Do you write many formulas? The LaTeX tutorial explains the marks between the dollar signs.

## A reference list

You need two files in the same folder. The first holds your sources. Zotero and Google Scholar can give you this text in a format called *BibTeX*.

**The file `refs.bib`**

```text
@article{lee2021,
  author = {Lee, Ana},
  title = {Commuting and pay},
  journal = {Journal of Examples},
  year = {2021}
}
```

**Your note**

```markdown
---
title: "Commuting and pay"
bibliography: refs.bib
---

Longer commutes go with higher
wages [@lee2021, p. 4].

## References
```

- `lee2021` is the short name of the source. It must be the same in both files.
- The lines between the two `---` are settings. They must be the first thing in the file.
- The list appears at the end, under your heading *References*. **For a PDF, leave this heading out.** Quarto adds its own there, and you would have two.

**In Word you get** *(Lee 2021, 4)*. In the PDF, the same source can appear as *[1, p. 4]*, because the two use different styles. Check what your journal wants.

## Common problems

**It looks finished, but it is wrong**

| What happened | Do this |
| --- | --- |
| `(wrong2020?)` in the text | The short name is not in `refs.bib`. Compare the spelling |
| A picture is missing | Use `![words](figures/pay.png)`, not `<img …>` |
| A list became one paragraph | Leave an empty line above it |
| The Word file is older than your note | Make it again after each change |

**It does not work**

| What you see | Do this |
| --- | --- |
| `command not found` or `not recognized` | Close VS Code and open it again. If that does not help, install Quarto again |
| The file cannot be found | Open the folder that contains the note, then try again |
| An error about permission | Close the Word file and repeat the step |

## Try it yourself

**1.** Turn one of your notes into a Word file. Compare the two: is every table, picture and footnote there?

**2.** Your co-author corrected the Word file. You then change the Markdown and make a new Word file. What happens to the corrections?

<details><summary>Answer</summary>

They are lost, because the new file replaces the old one. Keep a copy, and agree on one main file.

</details>

Next · [What do I do with the Markdown AI gives me?](Markdown_AI_Text.md)
