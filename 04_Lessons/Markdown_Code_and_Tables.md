# How do I make a small table or show code?

**Short answer:** In a table, `|` separates the cells and every row needs the same number. For code, put three backticks on the line above and three on the line below.

*The survey is made up.*

## A table of variables

```markdown
| Variable | Meaning | Unit | Missing |
|---|---|---|---|
| `wage` | Hourly pay | dollars | -99 |
| `hours` | Weekly work | hours | -99 |

Note: one row is one person.
```

**You see**

| Variable | Meaning | Unit | Missing |
| --- | --- | --- | --- |
| `wage` | Hourly pay | dollars | -99 |
| `hours` | Weekly work | hours | -99 |

Note: one row is one person.

| Part | Change it? |
| --- | --- |
| First line | Yes. These are the column names |
| Second line | Keep it. It needs one group of dashes for each column |
| Other lines | Yes. One line for each row |
| Empty line below | Keep it. Without it, your note can become a row |

The bars do not have to line up. Only their number matters.

**Numbers are easier to compare on the right.** Write `---:` instead of `---` under that column name.

### Four things to write for every variable

1. The exact name in the file.
2. What it means, in words.
3. The unit: dollars, years, 0 or 1.
4. The code for a missing value.

Say below the table what **one row** stands for: a person, a household, a country in one year.

## Is this the right place for a table?

| You have | Use |
| --- | --- |
| Up to about ten rows of short text | A Markdown table |
| Many rows, or numbers to calculate with | A spreadsheet or a data file. Link to it from the note |
| Long sentences in the cells | Headings and lists |
| A results table for a paper | LaTeX or Word |

## A few lines of code

````markdown
```python
adults = data[data["age"] >= 18]
print(len(adults))
```
````

**You see**

```python
adults = data[data["age"] >= 18]
print(len(adults))
```

- The word `python` is optional. Many programs use it to add colours.
- **The code does not run.** The note only shows it. A result written below it was typed by someone, so check it.
- For one word inside a sentence, use single backticks: `` `wage` ``.

Use the same block for anything that must stay exactly as it is, such as an error message.

## Common problems

**The page looks fine, but it is wrong**

| What happened | Do this |
| --- | --- |
| Part of a row disappeared | Count the cells. An extra cell is dropped without a warning |
| Words after a vertical bar disappeared | Use a comma or the word *or* instead |
| The note below is a row of the table | Leave an empty line after the table |
| `<country>` disappeared | Put backticks around it |

If a cell must show the bar itself, put a backslash before it: `north\|south`.

**You can see that it is wrong**

| What you see | Do this |
| --- | --- |
| Bars and dashes instead of a table | Check the second line, and leave an empty line above the table |
| The rest of the page looks like code | Add the three closing backticks |
| The quotation marks in the code are curly | Type them again as straight ones: `"` |

## A quick question

Look at this row. The table has three columns.

```markdown
| Variable | Meaning | Values |
|---|---|---|
| region | Home area | north|south |
```

<!-- quiz -->
**What will the reader see under “Values”?**

- north|south: **Not quite.** The bar between the two words starts a new cell.
- north: **Yes.** The word *south* lands in a fourth cell, and the table has only three. It disappears without a warning.
- Nothing, the whole row is lost: **Not here.** The first three cells stay. That is why the mistake is easy to miss.
<!-- /quiz -->

## Try it yourself

**1.** The meaning of `-99` has disappeared, and the note is inside the table. Repair both.

<!-- try: table:has(th:nth-child(3)):not(:has(tbody tr:nth-child(3))) + p | The missing-value code is back, and the note stands below the table. -->
```markdown
| Variable | Unit |
|---|---|
| wage | dollars | -99 |
| age | years |
Note: one row is one person.
```

<details><summary>Answer</summary>

```markdown
| Variable | Unit | Missing |
|---|---|---|
| wage | dollars | -99 |
| age | years | |

Note: one row is one person.
```

The empty cell for `age` raises a question: does it have no missing values, or does nobody know? Write down which.

</details>

**2.** Describe three variables from your own data. Ask someone who has never seen the file what one row stands for.

**Related:** [Why does my page look wrong?](Markdown_Fix_the_Page.md) · [README](Markdown_Finish_a_README.md)

Next · [How do I write a README that others can follow?](Markdown_Finish_a_README.md)
