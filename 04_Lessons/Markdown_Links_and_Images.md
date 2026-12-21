# Point to a file or a figure

<!-- margin: term | Relative path | The route from the folder of this note to the file. It survives moving the whole project. -->
<!-- margin: myth | It works on my computer, so it works | A path starting with a drive letter or your home folder exists only on your computer. -->

*Beginner · Links, images and relative paths*

Your note mentions a chart. A reader should be able to open it, today and after you move the whole project.

## The folder

A **folder** holds files. A **path** says how to get from one file to another.

```text
seminar-practice/
  notes.md
  sources.md
  figures/
    life-2007.png
```

## What you type in `notes.md`

```markdown
Read the [source list](sources.md).

![Life expectancy and GDP per person, 2007](figures/life-2007.png)
```

**What you see:** a link labelled *source list*, then the picture. The words in `[ ]` after `!` describe the picture for readers who cannot see it.

**Fix it here.** This link shows its punctuation. Make it a link.

<!-- try: a[href] | Now it is a link: no space between ] and (. -->
```markdown
Read the [source list] (sources.md).
```

The path `figures/life-2007.png` starts from the folder that holds `notes.md`. This is a **relative path**. It keeps working when you move `seminar-practice` as a whole.

## When the picture disappears

Move `notes.md` into a new folder `notes/` inside `seminar-practice`. The path now starts one level deeper. Go up one folder with `../`:

```markdown
![Life expectancy and GDP per person, 2007](../figures/life-2007.png)
```

| Broken | Why | Fixed |
|---|---|---|
| `(C:/Users/me/Desktop/life.png)` | Exists only on one computer | `(figures/life.png)` |
| `(Figures/Life.PNG)` | Capital letters do not match | `(figures/life.png)` |
| `[Notes](my notes.md)` | A space ends the address | `[Notes](my_notes.md)` |

The practice editor on the website does not load pictures or open your local files. Try this in your own folder.

## Try it

Your note is in `seminar-practice/notes/`, and `sources.md` is one level up. Write the link.

<details>
<summary>Answer</summary>

```markdown
[source list](../sources.md)
```

</details>

**In one line.** `[words](path)` links, `![description](path)` shows a picture, and the path starts from the note.

**Next:** [Code and small tables](Markdown_Code_and_Tables.md) · [Quick answer: paths and images](../05_Topics/paths-and-images.md)
