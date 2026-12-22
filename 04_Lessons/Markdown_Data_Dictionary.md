# What does each column mean?

<!-- margin: term | Unit of observation | What one row stands for: here, one person. -->
<!-- margin: myth | A blank and -99 are the same | They are the same only if you write that rule down and apply it before you calculate. -->

*Intermediate · Data dictionary*

A data dictionary lists the variables in a file: name, meaning, unit and how missing values are marked. You need headings and tables from the beginner path.

## The input

A fictional file, `people.csv`:

```text
id,wage,hours
1,18,40
2,-99,38
3,24,45
```

## The dictionary

```markdown
# Data dictionary: people.csv

Fictional teaching data. One row is one person.

| Variable | Meaning           | Unit           | Missing |
|:---------|:------------------|:---------------|:--------|
| `id`     | Person identifier | none           | never   |
| `wage`   | Hourly wage       | USD per hour   | `-99`   |
| `hours`  | Usual work time   | hours per week | blank   |

## Rules

- `-99` means **not reported**. It is not a wage.
- Keep the original file unchanged.
```

The colon in `:---` aligns a column left. `---:` aligns right, which suits numbers.

## Why this matters

Averaging all three wages gives -19. Leaving out the unreported value gives 21 from two people. The table tells a reader, or an AI assistant you hand it to, which of the two is meant.

## Compare two layouts

A table suits a few short fields. When a definition needs a paragraph, give each variable its own heading instead:

```markdown
## `wage`

Hourly wage before tax, in US dollars. `-99` means not reported.
```

Headings can be linked to; table rows cannot.

## Change it

Add a column **Source**. Then add the variable `region`, with categories `north|south`. A `|` inside a cell must be written `\|`.

<details>
<summary>The new row</summary>

```markdown
| `region` | north\|south | none | blank | survey |
```

The row needs one cell for every column, so the header and the dash row need a fifth column too.

</details>

**In one line.** For every column write its meaning, unit and how a missing value looks.

**Next:** [Notes across several files](Markdown_Research_Folder.md) · [Example with a blank copy](../07_Examples/data-dictionary.md)
