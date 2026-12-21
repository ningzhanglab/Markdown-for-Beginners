# Renderer comparison

The same source can look different in different tools. Each cell below comes from running a small sample on 21 December 2026.

| Source | GitHub Markdown API | Pandoc 3.9 | This website | Practice editor |
|:--|:--|:--|:--|:--|
| `##Title` (no space) | Plain text | Plain text | **Becomes a heading** | Plain text |
| Backslash at line end | Line break | Line break | **Shows the backslash** | Line break |
| Table with a blank line before | Table | Table | Table | Table |
| Table directly after a sentence | Table | **Plain text** | **Plain text** | Table |
| `- [ ]` task | Box | Box | Box | Box |
| `~~old~~` | Struck through | Struck through | Struck through | Struck through |
| `[^1]` footnote | Footnote | Footnote | Footnote | Shows as typed |
| Front matter `---` | Divider and heading | Read as settings | Divider and heading | Divider and heading |
| `$x^2$` | Marked as math | Math | Math | Math |
| `mermaid` block | Highlighted code | Code | Diagram | Code |
| `<details>` | Fold-out | Fold-out | Fold-out | Shows as typed |

**How to read it**

- The GitHub column is the result of GitHub's Markdown API. The page you see on github.com can differ: it draws math and Mermaid in the browser and shows front matter as a table. Those page behaviors are not part of this test.
- "This website" means the pages of this course. It is stricter about blank lines and looser about the space after `#`.
- **Not tested:** VS Code, Obsidian, HackMD, StackEdit, Jupyter and Quarto.

**For files that must travel:** put a space after `#`, a blank line before every table and list, and use a blank line instead of a forced break.
