# Why does my page look wrong?

**Short answer:** Usually a space or an empty line is missing. Markdown never shows an error message. It always gives you a page, even when the page is wrong, so you have to look.

*All examples are made up.*

## Three checks that solve most problems

1. **Am I looking at the preview?** The source always shows the marks.
2. **Is there a space after the mark?** Write `# Title`, not `#Title`.
3. **Is there an empty line above and below?** Lists, quotations and tables all need one.

Change one thing at a time and look again.

## First, a page that looks fine

You copy a sentence from a paper and add your own view:

```markdown
> Longer commutes go with higher wages.
I doubt this for part-time workers.
```

<!-- see -->

> Longer commutes go with higher wages.
I doubt this for part-time workers.

<!-- /see -->

### Who is speaking?

<!-- quiz -->
**The page looks tidy. Who seems to say “I doubt this for part-time workers”?**

- You: **That was the plan.** But there is no empty line after the quotation, so your sentence is shown inside it.
- The author of the paper: **Yes.** Without an empty line, your sentence becomes part of the quotation. In six months you may quote it as the author’s.
- Nobody, the line disappears: **Not here.** The line is still on the page, but in the wrong place.
<!-- /quiz -->

### The repair

Put an empty line after the quotation. This is the kind of mistake to look for: **nothing seems broken, but the meaning has changed.**

```markdown
> Longer commutes go with higher wages.

I doubt this for part-time workers.
```

<!-- see -->

> Longer commutes go with higher wages.

I doubt this for part-time workers.

<!-- /see -->

## Five rules behind almost every problem

### Rule 1. Put a space after a mark at the start of a line

| You type | You see | Write instead |
| --- | --- | --- |
| `#Results` | #Results | `# Results` |
| `-Check the sample` | -Check the sample | `- Check the sample` |
| `-[ ] Draw the chart` | -[ ] Draw the chart | `- [ ] Draw the chart` |

### Rule 2. Leave an empty line between different things

A single Enter does not start a new paragraph. The next line simply joins the one above.

| You forget the empty line | What happens |
| --- | --- |
| between two paragraphs | They become one |
| after a quotation | Your words join the quotation |
| after a list | Your text joins the last item |
| after a table | Your note can become a row of the table |
| above `---` | The text above turns into a large heading |

### Rule 3. Spaces at the start of a line have a meaning

Put a smaller point under the **first letter** of the text above it. Under `1. ` that means three spaces.

```text
1. Clean the data
   - drop duplicates
2. Draw the chart
```

Do not indent an ordinary paragraph as you might in Word. Four spaces after an empty line turn it into a block of code.

With only two spaces, the point leaves its step and the list breaks into three:

```markdown
1. Clean the data
  - drop duplicates
2. Draw the chart
```

<!-- see -->

1. Clean the data
  - drop duplicates
2. Draw the chart

<!-- /see -->

### Rule 4. Marks in pairs must touch the words, and must be closed

| You type | You see | Write instead |
| --- | --- | --- |
| `** not **` | \*\* not \*\* | `**not**` |
| `[my notes] (notes.md)` | [my notes] (notes.md) | `[my notes](notes.md)` |
| three backticks, but only once | In many programs, everything after them becomes code | Add three backticks on their own line after the code |

### Rule 5. To show something exactly, use backticks

Some characters have a job in Markdown. Backticks switch it off.

| You type | What happens | Write instead |
| --- | --- | --- |
| `Replace <country> here` | The word *country* disappears | `` Replace `<country>` here `` |
| `18*40*52` | 18*40*52, with the stars gone | `` `18*40*52` `` |
| `* p<0.10, ** p<0.05` | The first star becomes a bullet | `\* p<0.10, \*\* p<0.05` |

In the last line, a **backslash** `\` before each star does the same job. It keeps the text in the normal typeface.

## Two things to check in every table

### Count the cells

Every row needs as many cells as the first row. An extra cell disappears without a warning. Here the meaning of `-99` is gone. To repair it, add a third column: a name in the first line and a third group of dashes below it.

```markdown
| Variable | Unit |
|---|---|
| wage | dollars | -99 means missing |
```

<!-- see -->

| Variable | Unit |
|---|---|
| wage | dollars | -99 means missing |

<!-- /see -->

### Look for vertical bars

Each `|` inside a cell starts a new cell. Write `\|` to show the character itself.

## Try it yourself

This note has **seven mistakes**. Two are easy to see. In the other five, nothing looks obviously broken. Repair them here.

<!-- try: .demo-h1 ~ blockquote + p ~ table:has(th:nth-child(4)) + p ~ ol:has(li:nth-child(2)):has(ul) ~ p + hr ~ p:has(a) | All seven are repaired. -->
```markdown
#Life expectancy and income

> Longer lives go with higher income.
I doubt this shows a cause.

| Variable | Meaning | Unit |
|---|---|---|
| life_exp | Life span | years | -99 |
Note: one row is one country.

1. Keep the year 2007.
  - Do not change the raw file.
2. Draw the chart.

The sample has 142 countries.
---

See [my notes] (notes.md).
```

<details><summary>Show the seven mistakes</summary>

| Where | What is wrong | Rule |
| --- | --- | --- |
| Title | No space after `#` | 1 |
| “I doubt this…” | Looks like part of the quotation | 2 |
| Table, last cell | The missing-value code `-99` disappears | Count the cells |
| “Note: one row…” | Becomes a row of the table | 2 |
| “Do not change…” | Two spaces instead of three, so the list breaks | 3 |
| “The sample has…” | Turns into a heading because of `---` | 2 |
| Link | A space between `]` and `(` | 4 |

</details>

<details><summary>Show the repaired note</summary>

```markdown
# Life expectancy and income

> Longer lives go with higher income.

I doubt this shows a cause.

| Variable | Meaning | Unit | Missing |
|---|---|---|---|
| life_exp | Life span | years | -99 |

Note: one row is one country.

1. Keep the year 2007.
   - Do not change the raw file.
2. Draw the chart.

The sample has 142 countries.

---

See [my notes](notes.md).
```

</details>

## Still wrong?

Look for what you see in [Why doesn’t mine look right?](../00_Start_Here/Markdown_Troubleshooting.md). If it is not there:

1. Copy the part that fails into a new file and cut it down to three lines.
2. Look for the rule that fits.
3. Open the file in another program. If it looks right there, the two programs treat that mark differently.
4. When you ask someone, send the **source**, not only a picture, and say which program you use. Remove private information first.

**You now know enough to start.** Write a note of your own. Look up the rest when you need it.

Next · [How do I write a reading note I can trust later?](Markdown_Reading_Notes.md)
