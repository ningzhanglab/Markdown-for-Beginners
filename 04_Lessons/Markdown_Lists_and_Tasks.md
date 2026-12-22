# Turn a paragraph into a checklist

<!-- margin: term | Task box | `- [ ]` is open and `- [x]` is done. It is an extension, but the brackets still read well without it. -->
<!-- margin: tip | Numbers | Most viewers count for you. Start the list at the right number and check the preview. -->

*Beginner · Lists, tasks and emphasis*

Your co-author sends one long line: "Before Friday check the sample, redraw the 2007 chart and ask who owns the codebook." You want to see at a glance what is done.

## What you type

```markdown
# Before Friday

- [ ] Check the sample
- [ ] Redraw the **2007** chart
- [x] Ask who owns the codebook

## Order of work

1. Open the data.
2. Count the rows.
3. Draw the chart.
```

**What you see:** three tasks, the last one ticked, then three numbered steps. Use bullets when order does not matter and numbers when it does.

## Change one thing

Remove the space after one dash: `-[ ] Check the sample`. That line stops being a list item. Each item needs a dash or number, then a space.

**Fix it here.** One task shows as ordinary text. Repair its line.

<!-- try: li:nth-of-type(3) input | All three lines are tasks. -->
```markdown
- [ ] Check the sample
-[ ] Redraw the 2007 chart
- [x] Ask who owns the codebook
```

## Put one item inside another

Indent the sub-item with spaces:

```markdown
- Check the sample
  - Count the countries
  - Note the missing ones
```

Some viewers need four spaces instead of two. Check the preview before you rely on the nesting.

## Try another note

Write three tasks for preparing an interview, with one already done, and bold the single word a reader must not miss.

<details>
<summary>One possible answer</summary>

```markdown
- [x] Book the room
- [ ] Print the consent form
- [ ] Charge the **recorder**
```

Check that each box has a space inside it (`[ ]`) or an `x` (`[x]`).

</details>

**In one line.** A dash or number, then a space; indent to put one item inside another.

**Next:** [Links and images](Markdown_Links_and_Images.md) · [Quick answer: lists](../05_Topics/lists.md)
