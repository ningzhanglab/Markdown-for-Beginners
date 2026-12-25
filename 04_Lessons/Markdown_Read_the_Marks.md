# What do these marks mean?

**Short answer:** About ten marks cover almost every note. A mark at the **start of a line** says what the whole line is. A mark **around a word** changes only that word.

*The quotation and the AI answer are made up.*

You do not need to learn them by heart. Read this page once and come back when you need it, or print the [cheat sheet](../06_Reference/Markdown_Quick_Card.md).

## One note, line by line

Go through the note one part at a time. You see what each part becomes on the page.

<!-- lines: What does each part become? -->
```markdown
# Life expectancy and income

## What the paper says

> Longer lives go with higher income.

I doubt this shows a cause.

| Variable | Unit |
|---|---|
| `life_exp` | years |

1. Keep the year 2007.
2. Draw the chart.

![Income and life](figures/life.png)

- [ ] **Check** the source
- [x] Count the countries
```

| Part | What the marks do |
| --- | --- |
| Main title | One `#` and a space. The mark itself disappears. |
| Section | Two `#` signs make a smaller title inside the note. |
| Quotation | The mark `>` says that these are someone else’s words. |
| Ordinary text | No mark at all. An empty line above it starts a new paragraph, so these words are yours. |
| Table | Vertical bars separate the cells. The row of dashes comes after the column names. |
| Steps | A number, a dot and a space. The program does the counting. |
| Picture | The mark `!` shows a picture. The words in `[ ]` describe it, and the address in `( )` says where it is. |
| Tasks | Empty brackets are still open, an x means done. Two stars on each side make a word bold. |
<!-- /lines -->

## The marks, to look up

### Marks at the start of a line

| Mark | Meaning |
| --- | --- |
| `# ` | Main title |
| `## ` | Section. `### ` is a smaller section inside it |
| `> ` | Quotation: someone else’s words |
| `- ` | Item in a list |
| `1. ` | Numbered step |
| `- [ ] ` and `- [x] ` | Task still open, task done. Some programs show the brackets instead of a box |
| no mark | Ordinary paragraph. An empty line starts a new one |

### Marks around words

| You type | You see | Used for |
| --- | --- | --- |
| `**142**` | **142** | Something important |
| `*wages*` | *wages* | Light emphasis |
| `` `life_exp` `` | `life_exp` | Names of files and variables, shown exactly as typed |
| `[my notes](notes.md)` | a link called *my notes* | A web page or another file |
| `![What it shows](figures/life.png)` | the picture | A figure. The words describe it for people who cannot see it |

### Marks for a whole block

| You see in the source | Meaning |
| --- | --- |
| Lines with vertical bars, and a row of dashes under the first | A table. The first line holds the column names |
| Three backticks on a line, some text, three backticks again | Code, shown exactly as typed. It does not run |
| `---` with an empty line above it | A line across the page |

A **backtick** is the small slanted mark `` ` ``. On many keyboards it is on the key above Tab, or to the left of 1.

## Read one line piece by piece

One line can hold several marks:

```markdown
- [ ] **Check** [my notes](notes.md)
```

| Piece | What it does |
| --- | --- |
| `-` | This line is an item in a list. |
| `[ ]` | A task that is still open. An x between the brackets would mean done. |
| `**Check**` | Bold, because it has two stars on each side. |
| `[my notes]` | The words of a link. This is what the reader sees. |
| `(notes.md)` | Where the link goes: a file called notes.md in the same folder. |

## Try it yourself

An assistant sends you this answer:

```markdown
## Summary

We use **142 countries** in *2007*.

1. Load `gapminder.csv`.
2. Keep one year.

> Richer countries live longer.
```

**1.** Which words will be bold? Which line is shown as a quotation?

<details><summary>Answer</summary>

*142 countries* is bold. The last line is shown as a quotation. Ask who said it: the mark does not prove that the words come from a source.

</details>

**2.** What is `gapminder.csv`, and why does it have backticks?

<details><summary>Answer</summary>

It is the name of a file. Backticks show it exactly as typed.

</details>

**3.** Make three changes: turn the title into a main title, make *Keep one year* a task that is done, and remove the bold.

<!-- try: .demo-h1 | The title is a main title now. Compare the other two changes with the answer below. -->
```markdown
## Summary

We use **142 countries** in *2007*.

1. Load `gapminder.csv`.
2. Keep one year.
```

<details><summary>Answer</summary>

```markdown
# Summary

We use 142 countries in *2007*.

- [ ] Load `gapminder.csv`.
- [x] Keep one year.
```

Both steps became tasks here, so that they stay in one list.

</details>

Next · [Why does my page look wrong?](Markdown_Fix_the_Page.md)
