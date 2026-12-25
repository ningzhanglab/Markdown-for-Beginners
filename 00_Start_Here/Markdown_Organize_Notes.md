# Organize your notes

*Older lesson.* The current page is [How do I write a list or a set of steps?](../04_Lessons/Markdown_Lists_and_Tasks.md)

Your seminar starts in ten minutes. You wrote “Check the sample, find the chart and ask about missing countries.” Which part do you need during the discussion?

## A note you can scan

**Before the talk**

- [ ] Find the 2007 chart.
- [ ] Check which countries are included.

**Ask the speaker**

How did you decide which countries to include?

## How to write it

```markdown
# Seminar note

## Before the talk

- [ ] Find the **2007** chart.
- [ ] Check which countries are included.

## Ask the speaker

How did you decide which countries to include?
```

One `#` names the note. Two `##` introduce sections of equal importance. Leave a space after the marks. A blank line separates paragraphs even when an ordinary line break disappears in the preview.

Use `- ` for a list. Add `[ ]` and a space for an unfinished task. When you have checked the sample, change the space inside the brackets to `x`. Some viewers show the symbols instead of a box. The text still records your decision.

The stars around `**2007**` draw attention to the year. Removing the stars changes the emphasis. Changing the digits changes the request.

## Leave a way back to the source

Write `[Seminar notes](notes.md)` to link to a file beside this one. The words in brackets are the label. The parentheses tell the reader’s software where to look. A file on your computer won’t open from this web exercise. Try the link in your own folder after saving both files.

## Try it yourself

Studying interviews? Keep the two headings and replace the question with “How did you recruit participants?” A useful task might be `- [ ] Check the recruitment criteria.` Use invented examples here and keep confidential material in your approved workspace.

You can stop with a short list and a question. For a longer note, see the handbook’s seminar template in section 33.

[Next · Read research instructions](Markdown_Read_Instructions.md) · [First note](Markdown_First_Note.md)
