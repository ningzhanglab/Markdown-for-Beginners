# Footnotes, front matter, citations and cross-references

<!-- margin: term | Front matter | Settings between two --- lines at the very top of a file. -->

<!-- handbook: 21, 23, 24, 25, 47 -->

```markdown
---
title: "Notes"
---

A claim.[^1]

[^1]: The note text.
```

**You should see** settings read by the tool and a numbered footnote.

**If `[^1]` or `[@key]` appears literally,** the viewer does not support it. Fallback: write the author, year and page in the sentence. `[@key]` needs Pandoc or Quarto plus a bibliography file.

**Keep in mind:** front matter only counts at the very top of the file.
