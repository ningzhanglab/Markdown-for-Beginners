# Did AI change what I wrote?

**Short answer:** Often, and it does not always tell you. Keep your own version. Compare numbers, small words and limits, and count the points.

*The project, the table and the AI text are made up. You do not need an AI account to follow this page.*

## See it once

You ask an assistant to tidy your notes. Look for the difference before you open the answer.

<!-- versions: 2,3 -->
**Your notes**

```text
- city survey, 2023
- 246 workers
- 21 had no wage, left out
- we do not claim a cause
- wages are per hour
```

**The tidy version**

```text
## Data
- City survey, 2023
- 246 workers
- Hourly wages

## Finding
- Longer commutes
  raise wages
```

<details>
<summary>What went wrong?</summary>

Two things. The 21 people without a wage are gone. And *we do not claim a cause* became its opposite: *raise wages*. The new version looks better and is less true.

</details>
<!-- /versions -->

## Five things to compare

1. **Numbers.** Is each one the same as in your source?
2. **Small words:** *not*, *only*, *may*, *at least*.
3. **Limits and exceptions.** They are often left out when a text gets shorter.
4. **Names and quotations.** Search for each quotation in the paper itself.
5. **Anything new.** Where does it come from?

**Count as well.** Your note had five points. If four come back, one is missing.

## Let the computer show the changes

1. Keep your version as `notes.md`. Save the new one beside it as `notes-ai.md`.
2. In VS Code, select both files in the list on the left. Hold **Cmd** on a Mac or **Ctrl** on Windows for the second one.
3. Right-click and choose **Compare Selected**.

The changed lines are marked. If everything was rewritten, compare the two by hand, one point at a time.

If you use GitHub, it shows changes in the same way. The GitHub tutorial explains how.

## When AI copies a table for you

An assistant can turn a table from a paper into Markdown. That saves typing. But a wrong number in a neat table looks exactly like a right one.

Check three things against the paper:

1. **Count** the rows and the columns.
2. **Look at every sign:** minus signs, decimal points, stars and brackets. In many papers, the number in brackets is the standard error. It belongs to the number above it.
3. **Read the numbers you will use** one by one, from the paper to the copy. Check a few others too.

If you want to calculate with the numbers, look for the data file first. Then nobody has to copy anything.

### Compare these two

<!-- sides -->
**The table in the paper**

| Hourly wage | (1) | (2) |
|---|---|---|
| Commute | 0.012 | 0.007 |
| | (0.004) | (0.004) |
| Part-time | -0.085 | -0.062 |
| | (0.031) | (0.030) |
| Workers | 246 | 246 |

**The copy from AI**

| Hourly wage | (1) | (2) |
|---|---|---|
| Commute | 0.012 | 0.007 |
| | (0.004) | (0.004) |
| Part-time | 0.085 | -0.062 |
| | (0.031) | (0.030) |
| Workers | 246 | 246 |
<!-- /sides -->

### What is different?

<!-- quiz -->
**What would you write wrongly if you used the copy?**

- That there are 246 workers: **Not here.** This number is the same in both tables.
- That part-time workers earn more in column 1: **Yes.** The minus sign is gone. In the paper, part-time workers earn less in both columns.
- That commuting has no standard error: **Not quite.** It is there, in brackets below the number, in both tables.
<!-- /quiz -->

## Common problems

| What happened | Do this |
| --- | --- |
| You no longer have your own version | Look in the chat for what you pasted. Next time, save first |
| Every line is marked as changed | The text was rewritten. Ask again: *Change only the headings and lists. Keep my words* |
| The assistant says that it changed nothing | Compare anyway. Its report can be wrong too |
| A limit is gone | Put it back yourself, in your own words |
| A column of the table moved | Do not repair it cell by cell. Ask for the table again, or copy it by hand |

## Try it yourself

**1.** Your notes say *at least 35 hours a week*. The tidy version says *35 hours a week*. Does the difference matter?

<details><summary>Answer</summary>

Yes. Someone who works 40 hours belongs to the first group, but not clearly to the second. The number survived, and the rule changed.

</details>

**2.** You write *may explain part of the gap*. The new version says *explains the gap*. Which words are missing?

<details><summary>Answer</summary>

*May* and *part of*. Without them, the sentence claims more than you know.

</details>

**3.** Take a note of your own, without private information. Ask an assistant to shorten it, and use the five points above. Write down what was lost.

**Related:** [Say how you used AI](https://econ101.net/ai/walkthroughs/disclosure.html) in the AI tutorial · [Reading notes](Markdown_Reading_Notes.md)

Next · [How do I write a request AI can follow?](Markdown_AI_Request.md)
