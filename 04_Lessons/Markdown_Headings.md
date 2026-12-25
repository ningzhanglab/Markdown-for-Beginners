# Why is my title showing a `#`?

*Older lesson.* The current page is [What do these marks mean?](Markdown_Read_the_Marks.md)

<!-- margin: term | Rendered | The formatted view. The text you typed is the source; both are the same note. -->
<!-- margin: myth | More # makes a bigger title | It is the other way round: one # is the top level, and each extra # goes one level down. -->

You have a reading note for tomorrow's seminar. It should open with a title you can spot at a glance.

**Start with** the [six-line reading note](../00_Start_Here/Markdown_First_Note.md) in the practice editor on the website, or in any editor with a preview.

## What you type

```markdown
# Reading note

## Question
Do people live longer in richer countries?

## Evidence to find
- A chart for 2007
- [ ] Check the source and the unit of observation
```

**What you see:** a large title, *Reading note*, two smaller section headings, one question, a bullet and an unfinished task. The formatted view is called the **rendered** note. Some viewers show `[ ]` instead of an empty box. The note still says the same thing.

## Change one thing

Delete the space after the first `#`:

```text
#Reading note
```

In the practice editor and on GitHub, the title turns into ordinary text with a `#` in front: `#` marks a heading when a space follows it. A few tools are more forgiving, so always type the space. Put it back.

**Fix it here.** This title lost its space. Put it back.

<!-- try: .demo-h1 | The first line is a title again. -->
```markdown
#Reading note

## Question
```

## Change the level

Change `## Evidence to find` to `### Evidence to find`. The words stay the same, but the section now sits inside *Question*. Change it back: the evidence is not part of the question.

## Try another note

Write a title and two sections for an interview memo. Use invented material: where it comes from, and what to check next.

<details>
<summary>One possible answer</summary>

```markdown
# Interview memo

## Source
Transcript 04, lines 12-18 (fictional)

## Follow-up
- [ ] Check the date against the field notes
- [ ] Remove identifying details before sharing
```

Your wording can differ. Check that there is one title and that both sections are at the same level.

</details>

## If you asked an AI to tidy it

A suggested version reads:

```markdown
## Follow-up
- Check the date against the field notes
```

It looks cleaner. It also dropped "Remove identifying details before sharing" and the box that showed the date was still unchecked. Compare every line with your copy before you accept a rewrite. *(Teaching simulation.)*

## Save it

The practice editor does not keep drafts. Save the file as `notes.md`, open it again from your folder and check the title.

**In one line.** `#`, a space, then the words: the number of `#` is the level, not the font size.

**Next:** [Organize your notes](../00_Start_Here/Markdown_Organize_Notes.md) · [Quick answer: headings](../05_Topics/headings.md) · [My heading does not work](../00_Start_Here/Markdown_Troubleshooting.md)
