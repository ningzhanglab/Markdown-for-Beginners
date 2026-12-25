# Markdown cheat sheet

**You type** is the text you write. **You see** is the page it becomes. Keep the marks and change the words. Examples are made up.

## Inside a sentence

| I want | You type | You see |
| --- | --- | --- |
| Bold | `**result**` | **result** |
| Italic | `*wages*` | *wages* |
| File or variable name | `` `wage` `` | `wage` |
| Link | `[The survey](https://example.org)` | [The survey](https://example.org) |
| Crossed out | `~~old~~` | ~~old~~ |
| Show the mark itself | `\*wage\*` | \*wage\* |

## Titles and paragraphs

```markdown
# Commuting and pay

## Data

The survey is from 2023.

We use **one** city.
```

<!-- see -->

# Commuting and pay

## Data

The survey is from 2023.

We use **one** city.

<!-- /see -->

## A list

```markdown
- Data
  - Raw files
  - Clean files
- Figures
```

<!-- see -->

- Data
  - Raw files
  - Clean files
- Figures

<!-- /see -->

## Steps

```markdown
1. Copy the file.
   - Keep the original.
2. Count the rows.
```

<!-- see -->

1. Copy the file.
   - Keep the original.
2. Count the rows.

<!-- /see -->

## Tasks

```markdown
- [x] Read the paper
- [ ] Check Table 2
```

<!-- see -->

- [x] Read the paper
- [ ] Check Table 2

<!-- /see -->

## A quotation and your own view

```markdown
> We do not claim a cause. (p. 4)

Skills may explain both.
```

<!-- see -->

> We do not claim a cause. (p. 4)

Skills may explain both.

<!-- /see -->

## A table

```markdown
| Variable | Mean |
|---|---:|
| Age | 34.1 |
| Pay | 21.09 |
```

<!-- see -->

| Variable | Mean |
|---|---:|
| Age | 34.1 |
| Pay | 21.09 |

<!-- /see -->

## A picture

```markdown
![Pay by age](figures/pay.png)
```

<!-- see -->

![Pay by age](figures/pay.png)

<!-- /see -->

## Code

````markdown
```python
print(wage)
```
````

<!-- see -->

```python
print(wage)
```

<!-- /see -->

## A line across the page

```markdown
First part.

---

Second part.
```

<!-- see -->

First part.

---

Second part.

<!-- /see -->

## Where is my file?

A link and a picture use the same kind of address. It starts from the folder of your note.

| The file is | Address |
| --- | --- |
| beside this note | `notes.md` |
| in a folder beside this note | `figures/pay.png` |
| one folder up | `../notes.md` |
| a section on this page | `#data` |

## When it goes wrong

### The mark stays on the page

**Repair:** put a space after the mark: `# Results`.

```markdown
#Results
```

<!-- see -->

#Results

<!-- /see -->

### Two lines become one

**Repair:** put an empty line between them.

```markdown
The first line.
The second line.
```

<!-- see -->

The first line.
The second line.

<!-- /see -->

### Your view joins the quotation

**Repair:** put an empty line after the quotation.

```markdown
> We do not claim a cause.
I think they should.
```

<!-- see -->

> We do not claim a cause.
I think they should.

<!-- /see -->

### Your note joins the table

**Repair:** put an empty line after the table.

```markdown
| Variable | Mean |
|---|---:|
| Age | 34.1 |
One city only.
```

<!-- see -->

| Variable | Mean |
|---|---:|
| Age | 34.1 |
One city only.

<!-- /see -->

### A word disappears

**Repair:** put backticks around it: `` `<country>` ``.

```markdown
The mean wage in <country> is 21.
```

<!-- see -->

The mean wage in <country> is 21.

<!-- /see -->

### Three more

| You see | Check |
| --- | --- |
| The rest of the page looks like code | Three closing backticks |
| Bars instead of a table | The row of dashes, and an empty line above |
| No picture | Folder, spelling, capital letters |

## A whole note

```markdown
# Lee (2021): Commuting and pay

> We do not claim a cause. (p. 4)

Skills may explain both.

## To check

- [ ] Are part-timers included?
```

<!-- see -->

# Lee (2021): Commuting and pay

> We do not claim a cause. (p. 4)

Skills may explain both.

## To check

- [ ] Are part-timers included?

<!-- /see -->

## Before you share

Compare numbers, names and the word *not* with your source. Click the links. Remove private information, also from hidden comments.
