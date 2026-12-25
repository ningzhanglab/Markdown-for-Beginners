# Markdown for Research Notes

Turn a reading question into a note you can keep. No GitHub account required.

**[Edit a reading note](https://ningzhanglab.github.io/Markdown-for-Beginners/start-here/practice/)**

Read the example in your browser, or open the [plain-text note](00_Start_Here/Markdown_First_Note.md) offline. Change only the words *Reading note* to *Seminar note*. Keep the space after the hash. The title changes while your question stays the same.

```markdown
# Reading note

## Question
Do people live longer in richer countries?

## Evidence to find
- A chart for 2007
- [ ] Check the source and the unit of observation
```

## Learn it in three short pages

1. [Do I need to install Markdown?](04_Lessons/Markdown_Install_and_First_Note.md) Write your first note.
2. [What do these marks mean?](04_Lessons/Markdown_Read_the_Marks.md) Read any Markdown file.
3. [Why does my page look wrong?](04_Lessons/Markdown_Fix_the_Page.md) Find and repair problems.

[Look up everything else](04_Lessons/README.md) when you need it: reading notes, lists, links and pictures, tables and code, READMEs, notebooks, Word or PDF files, and three pages on [working with AI](04_Lessons/Markdown_AI_Text.md).

## Why learn it when AI can write it?

You do not have to memorise the marks. You still need to read what an assistant gives you, notice what went missing, say clearly what you want, and take your notes with you.

## Contents

| Section | Contents | When to use it |
|---|---|---|
| [Lessons](04_Lessons/) | Three pages to start, eleven to look up | Learning, or one task at a time |
| [Reference](06_Reference/README.md) | How do I write…?, the cheat sheet, what each program shows | You forgot a mark |
| [Start Here](00_Start_Here/) | Common problems, exercises, glossary, first note | Something looks wrong |
| [Topics](05_Topics/) | Longer answers, one idea each | You want to know why |
| [Examples](07_Examples/README.md) and [templates](03_Markdown_Templates/) | Finished files and blank copies | Start writing immediately |
| [Handbooks](01_Markdown_Handbooks/) and [cheat sheets](02_Markdown_Cheat_Sheets/) | The older version of this course; the editors guide | Only if you want the longer text |

### Start from a template

| Goal | Copy this file |
|---|---|
| Simple notes | [Minimal Note](03_Markdown_Templates/Markdown_Template_01_Minimal_Note.md) |
| Daily research log (optional R example) | [Research Notes](03_Markdown_Templates/Markdown_Template_02_Research_Notes.md) |
| Describe a project on GitHub | [Project README](03_Markdown_Templates/Markdown_Template_03_Project_README.md) |
| Notes for a class or lecture | [Class Notes](03_Markdown_Templates/Markdown_Template_04_Class_Notes.md) |
| Plan your week | [Weekly Plan](03_Markdown_Templates/Markdown_Template_05_Weekly_Plan.md) |
| Record decisions and action items | [Meeting Notes](03_Markdown_Templates/Markdown_Template_06_Meeting_Notes.md) |

### Quick references

- [Markdown cheat sheet](06_Reference/Markdown_Quick_Card.md) · [PDF](06_Reference/Markdown_Quick_Card.pdf)
- Older version: [Simple Cheat Sheet](02_Markdown_Cheat_Sheets/Markdown_Simple_Cheat_Sheet.md) · [PDF](02_Markdown_Cheat_Sheets/Markdown_Simple_Cheat_Sheet.pdf)
- Older version: [Advanced Cheat Sheet](02_Markdown_Cheat_Sheets/Markdown_Advanced_Cheat_Sheet.md) · [PDF](02_Markdown_Cheat_Sheets/Markdown_Advanced_Cheat_Sheet.pdf)
- [Setup and Editors Guide](01_Markdown_Handbooks/Markdown_Setup_and_Editors_Guide.md) · [PDF](01_Markdown_Handbooks/Markdown_Setup_and_Editors_Guide.pdf)
- [Why doesn't mine look right?](00_Start_Here/Markdown_Troubleshooting.md) · [PDF](00_Start_Here/Markdown_Troubleshooting.pdf)
- [Glossary](00_Start_Here/Markdown_Glossary.md) · [PDF](00_Start_Here/Markdown_Glossary.pdf)

## Which editor?

| If you want... | Try |
|---|---|
| A file editor already familiar to many developers | VS Code |
| To edit a repository README online | GitHub's web editor |
| A personal linked-note library | Obsidian |
| A browser-based collaborative note | HackMD |
| A live-preview Markdown editor | Typora, MarkText, or a similar editor |
| Code, citations, and multi-format output | Quarto |

VS Code supports Markdown previews without an extra extension. See the [editor guide](01_Markdown_Handbooks/Markdown_Setup_and_Editors_Guide.md) for more detail.

**Portability note:** Basic Markdown travels well between editors. Math, footnotes, callouts, and citations can differ between GitHub Flavored Markdown, Obsidian, and Quarto. Check the renderer when sharing a document.

## About the formats

- **`.md`** — editable source, rendered on GitHub.
- **`.pdf`** — printable reading reference.

Download the repository through **Code → Download ZIP** if you do not use Git.

The website under [`website/`](website/) is built automatically from these same files; see [website/README.md](website/README.md).

## Companion collection

For research papers, equations, typeset homework, and academic presentations, see [LaTeX for Beginners](https://github.com/ningzhanglab/LaTeX-for-Beginners).

## License

Copyright (c) 2026 Ning Zhang. Everything in this repository is licensed under the [MIT License](LICENSE). You may use, copy, modify, and share it for any purpose, including commercially, as long as you keep the copyright notice and license text with the files. What you write using the templates belongs to you.

## Source and maintenance

Separated from the original combined [Writing Toolkit](https://github.com/ningzhanglab/For-beginner-Latex-Markdown-and-more), preserving its lesson files and PDF reading copies. Folders 00 to 03 group the original course materials. The PDFs are built from the `.md` files with the settings in [`build/`](build/); see [build/README.md](build/README.md).

Keep personal or confidential research data out of public repositories.
