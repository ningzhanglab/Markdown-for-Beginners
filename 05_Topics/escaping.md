# Show a symbol literally; quotes and dividers

<!-- margin: term | Escape | A backslash before a mark shows the mark instead of using it. -->

<!-- handbook: 7, 15, 16 -->

```markdown
\# not a heading
\*not italic\*
> a quoted line

---
```

**You should see** the `#` and `*` as typed, an indented quotation and a horizontal line.

**For names such as `my_file_name`,** backticks are clearer than backslashes.

**Try it.** Add `\` before each mark and watch it appear.

<!-- try -->
```markdown
# not a heading
*not italic*
```

**Keep in mind:** leave a blank line above `---`. Directly under a line of text it turns that line into a heading.
