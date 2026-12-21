# Markdown quick card

## Write

| I want to | Type | Watch for |
|:--|:--|:--|
| Title, section | `# Title`, `## Section` | Space after `#` |
| New paragraph | a blank line | One Enter is not enough |
| Line break | `\` at the end of a line | Varies by viewer |
| Bold, italic | `**bold**`, `*italic*` | No space inside the marks |
| Bullet, number | `- item`, `1. step` | Space after the mark |
| Nested item | indent with 2 to 4 spaces | Preview it |
| Task | `- [ ] to do`, `- [x] done` | Extension |
| Quote | `> text` | |
| Divider | `---` | Blank line above |
| Literal symbol | `\#`, `\*`, `\_` | Or use backticks |

## Link and show

| I want to | Type | Watch for |
|:--|:--|:--|
| Web link | `[label](https://example.com)` | No space before `(` |
| Local file | `[log](notes/log.md)` | Relative to this note |
| Up one folder | `../file.md` | |
| Heading link | `[see](#results)` | Names vary by viewer |
| Image | `![description](figures/a.png)` | Capital letters count |
| Code in a line | `` `file.csv` `` | |

Code block: three backticks on their own line, before and after.

````markdown
```python
print("hello")
```
````

## Tables

```markdown
| Name | Value |
|:-----|------:|
| a    |     1 |
```

`:---` left, `:---:` center, `---:` right. A `|` inside a cell is `\|`.

## Extensions: check the viewer first

| Feature | Type | Fallback |
|:--|:--|:--|
| Math | `$x^2$`, `$$ ... $$` | Say it in words |
| Footnote | `[^1]` and `[^1]: text` | Put it in the sentence |
| Diagram | code block labelled `mermaid` | Describe the steps |
| Citation | `[@key]` (Pandoc, Quarto) | Author, year, page |
| Comment | `<!-- text -->` | Not private |

## It looks wrong

| You see | Check |
|:--|:--|
| `##Title` as text | Space after `#` |
| Lines joined | Blank line |
| Everything grey | Closing backticks |
| Table as text | Dash row, blank line above |
| No image | Path, capitals, extension |
| File `notes.md.txt` | Remove the final `.txt` |

## Before you share

Read numbers, names and "not" against your source. Check links where the reader will open them. Remove private data, including in comments.
