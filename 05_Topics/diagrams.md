# Diagrams with Mermaid

**Type** a code block labelled `mermaid`. This small flow reads left to right.

```markdown
graph LR
  A[Raw data] --> B[Cleaned data]
  B --> C[Figure]
```

Put those lines inside a fence that starts with three backticks and the word `mermaid`.

**You should see** three boxes joined by arrows:

```mermaid
graph LR
  A[Raw data] --> B[Cleaned data]
  B --> C[Figure]
```

**If you see the text instead,** the viewer does not draw Mermaid. GitHub does; many editors need an extension.

**Fallback:** state the same order in words. "Raw data is cleaned, and the cleaned data produces the figure."

**When to use it:** short flows that change often. For publication figures, export an image from a drawing or plotting tool.

**Common mistakes:** a missing `graph LR` line; brackets that do not close; labels containing `(` or `)` without quotes, as in `A["Wage (USD)"]`.

**Privacy:** a diagram's source is as readable as any other text in the file.
