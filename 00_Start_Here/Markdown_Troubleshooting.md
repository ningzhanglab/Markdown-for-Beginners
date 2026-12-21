# Why Doesn't Mine Look Right?

Most Markdown problems come from a few small slips. Find the symptom, compare what you typed with the fix, and try again.

## My heading shows `##Results` instead of a heading

A heading needs a **space** after the `#` signs.

```text
##Results       wrong
## Results      right
```

## Two paragraphs run together

Markdown starts a new paragraph only after a **blank line**. A single line break is usually ignored.

````markdown
This is the first paragraph.
This is the second paragraph.   <- joins the first one

This is the first paragraph.

This is the second paragraph.   <- separate paragraph
````

## Everything after one point turns into a grey code box

A code block was opened with three backticks but never closed. Every opening fence needs a closing fence.

````markdown
```r
summary(df)

Next paragraph...        <- still inside the code block
````

Add three backticks on a line by themselves after the last line of code.

## My bold text did not turn bold

There must be **no spaces** just inside the stars.

```text
** Important **     wrong
**Important**       right
```

## My list did not appear as a list

Each item needs a dash (or number) **followed by a space**. It is also safest to leave a blank line before the list.

```text
-item one           wrong
- item one          right
```

## Part of my text turned italic or bold by accident

The signs `*` and `_` mean emphasis. A name written between underscores, or text between stars, is treated as formatting. Put names, file names, and symbols in backticks so they show exactly as typed.

```text
The file _draft_ is ready.       "draft" turns italic
The file `_draft_` is ready.     shows _draft_ exactly
```

## My image does not show

Check these in order:

1. The file name, including capital letters and the extension.
2. The path is **relative to the Markdown file**, not an address on your own computer.
3. The image file was actually saved or uploaded with the project.

```text
![Chart](/Users/me/Desktop/chart.png)    wrong: only works on your computer
![Chart](figures/chart.png)              right
```

## A link does not work

Spaces inside the address break a link. Rename the file without spaces (best), or write `%20` for each space.

```text
[Notes](my notes.md)     wrong
[Notes](my_notes.md)     right
```

## My table shows as plain text

A table needs a separator row (dashes) under the header row. Put a blank line before it: some viewers need one.

```markdown
| Name | Score |
|---|---:|
| Ana | 12 |
```

## A table has an extra column

A literal vertical bar inside a cell is read as a column break. Write a backslash before it, or reword the cell.

## Math prints as `$x^2$`

The tool you are using may not support math. GitHub and the VS Code preview do; some simple viewers do not. Check where the file will be read.

## `[@smith2024]` or `[^1]` appears literally

Citations like `[@smith2024]` need Pandoc or Quarto with a bibliography file. Footnotes like `[^1]` need a viewer that supports footnotes. In a simpler viewer they show as typed.

## A small table appears at the top of my file on GitHub

That is **front matter**: settings between two lines of `---` at the very top of the file. GitHub shows it as a table. It is not a mistake.

## A nested list is flat

The sub-item is not indented far enough for this viewer. Indent it under the text of the item above, trying two spaces and then four. Preview again.

## A task box shows as `[ ]`

The viewer does not support task lists. The note still reads correctly. Check that there is a space between the brackets and after them.

## A footnote or front matter looks odd in the practice editor

The practice preview does not support footnotes or front matter. It shows `[^1]` as typed and treats the `---` block as a divider and a heading. Check such files where they will be read.

## A heading link does not jump

Viewers build heading names differently, especially with punctuation or repeated headings. Open the page, copy the link from the heading itself and use that.

## A diagram shows as code

The viewer does not draw Mermaid. State the steps in words next to the block, or export an image.

## Check the fix

After any change: preview again, compare numbers and names with your source, save, close and reopen the file.

## Still stuck?

Paste your text into the practice editor on the website, or into a different Markdown viewer. If it looks right there, the problem is the tool you were using, not your Markdown. See the glossary in `Markdown_Glossary.md` for unfamiliar words.

## My note looks like ordinary text

That is what a source file looks like. Check the preview and the space after `#`. If the preview is unavailable, compare your text with the static example.

## The name ends in .md.txt

Show the complete filename. For a plain-text copy, remove only the final `.txt` and reopen the file. Renaming a Word document does not convert it to plain text.

## I copied the note but cannot find a file

Paste it into a text editor and save it. If you downloaded a copy, check Downloads. If the page has closed and you have no file or clipboard copy, the editor cannot recover the draft.
