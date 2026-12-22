# Keep a project in several short files

<!-- margin: term | Heading link | `file.md#question` jumps to the heading Question. Click it where the note will be read. -->

*Intermediate · Linked notes*

One long note becomes hard to scan. Split it, then link the parts.

## The folder

```text
study/
  README.md
  notes/
    reading.md
    log.md
```

## `README.md`

```markdown
# Study

- [Reading notes](notes/reading.md)
- [Research log](notes/log.md)
```

## `notes/log.md`

```markdown
# Research log

[Back to the project](../README.md)

## 2007 sample

Kept the 2007 rows in a new table. Original file unchanged.
See the [question](reading.md#question).
```

A link ending in `#question` jumps to the heading `## Question`. Most viewers build that name by lowering the capitals and turning spaces into hyphens. Punctuation is handled differently between tools, so click each link where the note will be read.

## Break it

Move `log.md` up into `study/`. Both of its links now point to the wrong place. Which two paths change?

<details>
<summary>Answer</summary>

`../README.md` becomes `README.md`, and `reading.md#question` becomes `notes/reading.md#question`.

</details>

**In one line.** Short files plus relative links are easier to keep than one long note.

**Next:** [Reading notes and research log](Markdown_Reading_Notes.md) · [Quick answer: links](../05_Topics/links.md)
