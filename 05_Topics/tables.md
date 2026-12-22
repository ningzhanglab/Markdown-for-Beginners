# Tables: my table shows as plain text

<!-- margin: term | Delimiter row | The row of dashes under the headings. It tells the viewer this is a table. -->

<!-- handbook: 17, 18, 45 -->

**Do this.** Put a row of dashes under the header, one group for each column. Leave a blank line before the table.

```markdown
| Variable | Unit           |
|----------|----------------|
| wage     | USD per hour   |
| hours    | hours per week |
```

**You should see** two columns headed *Variable* and *Unit*. The columns in your source do not need to line up.

**If not**

1. Count the header cells and the dash groups. They should match.
2. Check for a blank line above the table. Some viewers need it.
3. A `|` inside a cell starts a new column. Type `\|`.
4. Still plain text? Your viewer may not support tables. Use one list item per row.

**Fix it here.** Add the row of dashes.

<!-- try: table tbody tr | It is a table now. -->
```markdown
| Variable | Unit |
| wage     | USD per hour |
```

**Keep in mind:** tables are an extension to core Markdown. For panels or merged column headings, use LaTeX or generated output.
