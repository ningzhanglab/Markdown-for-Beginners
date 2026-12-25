# Why doesn’t mine look right?

**Short answer:** Find what you see and make the change. If it is not here, use the [three checks](../04_Lessons/Markdown_Fix_the_Page.md).

Start with the first part. Those problems are the easiest to miss.

## It looks fine, but it is wrong

| What happened | Why | Do this |
| --- | --- | --- |
| Your comment is part of a quotation | No empty line after the quotation | Add one |
| Text after a list is part of the last item | No empty line after the list | Add one, and start at the left edge |
| Part of a table row is gone | The row has more cells than the first line | Add a column, or remove the extra bar |
| Words after a bar in a cell are gone | Each bar starts a new cell | Write *or*, or put a backslash before the bar |
| The note is a row of the table | No empty line after the table | Add one |
| `<country>` is gone | Text in `< >` is read as a command for the page | Put backticks around it |
| Smaller points left their step | Two spaces instead of three | Put them under the first letter of the step |
| “See step 3” is wrong | You added a step. The numbers changed, your sentence did not | Correct the sentence |
| A picture shows only on your computer | The address begins with your own folders | Start from the note’s folder, such as `figures/pay.png` |

## A mark shows on the page

| What you see | Do this |
| --- | --- |
| All the marks | You are looking at the source. Open the preview |
| `#Title` or `-item` | Add a space after the mark |
| `** not **` | Remove the spaces inside: `**not**` |
| `[My notes] (notes.md)` | Remove the space before `(` |
| `[ ]` instead of a box | This program does not draw boxes. The list still works |
| `$x^2$` | This program does not show formulas. Say it in words |
| Bars and dashes | Check the second line of the table, and add an empty line above it |

## Something changed by itself

| What you see | Do this |
| --- | --- |
| Two lines run together | Leave an empty line between them |
| A sentence became a large heading | Leave an empty line above `---` |
| A star became a bullet: `* p<0.10` | Write `\* p<0.10` |
| `2007.` began a numbered list | Write *In 2007, …* |
| The stars in `18*40*52` are gone | Put backticks around it |
| `__init__` became bold | Put backticks around it |
| Words are crossed out on GitHub | Look for two `~` signs. Write *25 to 35* |
| A name became a link on GitHub | Look for `@`. Put backticks around it |

## Part of the page looks like code

| What you see | Do this |
| --- | --- |
| One paragraph | Remove the spaces at the start of the line |
| Everything from one point on | Add three backticks on their own line after the code |

## Links, pictures and files

| What you see | Do this |
| --- | --- |
| A link does not open | For a website, begin with `https://`. For a file, check folder and spelling |
| It works on your computer, not on GitHub | Compare capital letters, and check that you uploaded the file |
| A link where the picture should be | Add `!` at the front |
| `notes.md.txt` | Show file name extensions, then remove the last `.txt` |
| No preview button in VS Code | Save the file with the ending `.md` |

## It looks different in another program

Both programs may be right. Not every program knows every mark. See [what works where](../06_Reference/README.md).

## More about one problem

### My heading shows `##Results` instead of a heading

A heading needs a **space** after the `#` signs.

```text
##Results       wrong
## Results      right
```

### Two paragraphs run together

Markdown starts a new paragraph only after a **blank line**. A single line break is usually ignored.

````markdown
This is the first paragraph.
This is the second paragraph.   <- joins the first one

This is the first paragraph.

This is the second paragraph.   <- separate paragraph
````

### Everything after one point turns into a grey code box

A code block was opened with three backticks but never closed. Every opening fence needs a closing fence.

````markdown
```r
summary(df)

Next paragraph...        <- still inside the code block
````

Add three backticks on a line by themselves after the last line of code.

### My bold text did not turn bold

There must be **no spaces** just inside the stars.

```text
** Important **     wrong
**Important**       right
```

### My list did not appear as a list

Each item needs a dash (or number) **followed by a space**. It is also safest to leave a blank line before the list.

```text
-item one           wrong
- item one          right
```

### Part of my text turned italic or bold by accident

The signs `*` and `_` mean emphasis. A name written between underscores, or text between stars, is treated as formatting. Put names, file names, and symbols in backticks so they show exactly as typed.

```text
The file _draft_ is ready.       "draft" turns italic
The file `_draft_` is ready.     shows _draft_ exactly
```

### My image does not show

Check these in order:

1. The file name, including capital letters and the extension.
2. The path is **relative to the Markdown file**, not an address on your own computer.
3. The image file was actually saved or uploaded with the project.

```text
![Chart](/Users/me/Desktop/chart.png)    wrong: only works on your computer
![Chart](figures/chart.png)              right
```

### A link does not work

Spaces inside the address break a link. Rename the file without spaces (best), or write `%20` for each space.

```text
[Notes](my notes.md)     wrong
[Notes](my_notes.md)     right
```

### My table shows as plain text

A table needs a separator row (dashes) under the header row. Put a blank line before it: some viewers need one.

```markdown
| Name | Score |
|---|---:|
| Ana | 12 |
```

### A table has an extra column

A literal vertical bar inside a cell is read as a column break. Write a backslash before it, or reword the cell.

### Math prints as `$x^2$`

The tool you are using may not support math. GitHub and the VS Code preview do; some simple viewers do not. Check where the file will be read.

### `[@smith2024]` or `[^1]` appears literally

Citations like `[@smith2024]` need Pandoc or Quarto with a bibliography file. Footnotes like `[^1]` need a viewer that supports footnotes. In a simpler viewer they show as typed.

### A small table appears at the top of my file on GitHub

That is **front matter**: settings between two lines of `---` at the very top of the file. GitHub shows it as a table. It is not a mistake.

### A nested list is flat

The sub-item is not indented far enough for this viewer. Start it under the first letter of the item above: two spaces under `- `, three under `1. `. Preview again.

### A task box shows as `[ ]`

The viewer does not support task lists. The note still reads correctly. Check that there is a space between the brackets and after them.

### A footnote or front matter looks odd in the practice editor

The practice preview does not support footnotes or front matter. It shows `[^1]` as typed and treats the `---` block as a divider and a heading. Check such files where they will be read.

### A heading link does not jump

Viewers build heading names differently, especially with punctuation or repeated headings. Open the page, copy the link from the heading itself and use that.

### A diagram shows as code

The viewer does not draw Mermaid. State the steps in words next to the block, or export an image.

### Check the fix

After any change: preview again, compare numbers and names with your source, save, close and reopen the file.

### Still stuck?

1. Copy the part that fails into a new file.
2. Take lines away until only the problem is left.
3. Paste it into the practice editor on the website. If it looks right there, your other program treats that mark differently.
4. Ask someone. Send those few lines, say which program you use, and what you expected.

Remove names and private information first. See the glossary in `Markdown_Glossary.md` for unfamiliar words.

### My note looks like ordinary text

That is what a source file looks like. Check the preview and the space after `#`. If the preview is unavailable, compare your text with the static example.

### The name ends in .md.txt

Show the complete filename. For a plain-text copy, remove only the final `.txt` and reopen the file. Renaming a Word document does not convert it to plain text.

### I copied the note but cannot find a file

Paste it into a text editor and save it. If you downloaded a copy, check Downloads. If the page has closed and you have no file or clipboard copy, the editor cannot recover the draft.
