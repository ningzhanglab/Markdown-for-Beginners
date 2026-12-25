# Why does my note look different in another program?

**Short answer:** Your file did not change. Each program turns the marks into a page in its own way. The common marks work almost everywhere. The special ones do not.

Think of a recipe cooked in two kitchens. The recipe is your file. The dish is the page.

## Four habits that travel well

1. **Leave an empty line** before and after every list, table, quotation and block of code. Some programs manage without it. Others do not.
2. **Use the common marks** for anything important. They are all on the [cheat sheet](../06_Reference/Markdown_Quick_Card.md).
3. **Look at the page where your reader will see it.** A good preview in VS Code does not prove that GitHub or Word shows the same.
4. **Keep the meaning in the words.** If a colour or a box disappears, the sentence should still make sense.

## See the difference

This list has no empty line above it. With one after the colon, both programs show a list. Without it, they disagree:

```markdown
Bring to the interview:
- consent form
- recorder
```

<!-- sides -->
**On GitHub and in VS Code**

Bring to the interview:

- consent form
- recorder

**In a Word file made with Pandoc**

Bring to the interview: - consent form - recorder
<!-- /sides -->

## What changes most often

| You use | What can happen | Safer |
| --- | --- | --- |
| One Enter inside a paragraph | A file on GitHub joins the lines. A **comment** on GitHub keeps them apart | An empty line |
| `- [ ] task` | Some programs show the brackets | Fine to use. The list still works |
| `[^1]` for a footnote | VS Code shows a broken link | Put the note in the sentence |
| `[[My notes]]` from Obsidian | GitHub shows the brackets | `[My notes](notes.md)` |
| `> [!NOTE]` | A coloured box on GitHub. An ordinary quotation elsewhere | **Note:** and a sentence |
| Colours, fonts, spacing | Every program has its own | Do not rely on them |

The full list is in [How do I write…?](../06_Reference/README.md)

## Which program should I check?

| Your reader opens it in | Check it in |
| --- | --- |
| GitHub | GitHub, after you upload the file |
| Jupyter or Colab | The same notebook program |
| Word or a PDF | The finished file, page by page |
| You do not know | Use only common marks |

## Common problems

| What happened | Do this |
| --- | --- |
| A list became one long line | Add an empty line above it |
| A box or a footnote shows its brackets | Use the safer form in the table above |
| Pictures are missing after you sent the note | Send the whole folder, not only the note |
| It looked right last month | The program may have changed. The four habits protect you |

## Try it yourself

**1.** A classmate sends a note written in Obsidian. On GitHub you see `[[Interview 3]]`. Is something lost?

<details><summary>Answer</summary>

The words are there, but the link does not work. Ask for the file name and write `[Interview 3](interview-3.md)`.

</details>

**2.** You write **red text means “not checked”** at the top of a note. Why is that a bad idea?

<details><summary>Answer</summary>

Ordinary Markdown has no mark for colours. In another program, or on a black and white print, the warning disappears. Write *not checked* in words.

</details>

Next · [How do I write text in Jupyter or Colab?](Markdown_Notebooks.md)
