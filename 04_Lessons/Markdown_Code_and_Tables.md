# Show a command and a small table

<!-- margin: term | Backtick | The mark `, usually above the Tab key. It is not an apostrophe. -->
<!-- margin: tip | Spacing | The columns of a table need not line up in your source. The dashes and the | marks do the work. -->

*Beginner · Code and tables*

A collaborator needs the exact file name, the exact line you ran and a list of what two variables mean.

## Names inside a sentence

```markdown
Open `notes.md` and check the column `life_exp`.
```

Backticks show text exactly as typed. The underscore in `life_exp` stays an underscore.

## Several lines

Put three backticks on their own line before and after. The word after the first three names the language.

````markdown
```python
sample = data[data["year"] == 2007]
print(len(sample))
```
````

Showing code does not run it. Markdown only displays these lines.

## A small table

```markdown
| Variable | Meaning                  |
|----------|--------------------------|
| year     | Calendar year            |
| life_exp | Life expectancy at birth |
```

The row of dashes turns the line above it into column headings. The columns do not need to line up in your source.

## Break it, then repair it

Delete the closing three backticks. Everything after the code turns into code. Add them back. Then delete the row of dashes: the table becomes a line of text with `|` marks.

**Fix it here.** This table is missing its row of dashes. Add it under the headings.

<!-- try: table tbody tr | The dash row turned the first line into headings. -->
```markdown
| Variable | Meaning |
| year     | Calendar year |
| life_exp | Life expectancy |
```

## Try another

Make a two-column table for two variables from your own field. Use invented or public names.

<details>
<summary>One possible answer</summary>

```markdown
| Variable | Meaning        |
|----------|----------------|
| wage     | USD per hour   |
| hours    | Hours per week |
```

</details>

**In one line.** Backticks keep text exact; a row of dashes makes a table.

**Next:** [Check an AI edit](../00_Start_Here/Markdown_Read_Instructions.md) · [Quick answer: tables](../05_Topics/tables.md) · [Quick answer: code](../05_Topics/code.md)
