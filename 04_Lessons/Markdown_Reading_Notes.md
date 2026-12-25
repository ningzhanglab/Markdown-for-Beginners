# How do I write a reading note I can trust later?

**Short answer:** Keep three things apart: what the paper says, what you think, and what you still need to check. Give each one its own heading.

*The paper and its findings are made up.*

## Copy this pattern

Replace the words in capitals.

```markdown
# AUTHOR (YEAR): SHORT TITLE

**Question:** WHAT DO THEY ASK?

## What the paper says

> EXACT WORDS. (p. PAGE)

In my words: MAIN FINDING (p. PAGE)

## What I think

YOUR VIEW

## To check

- [ ] WHAT YOU ARE NOT SURE ABOUT
```

## A finished note

In six months you can still tell who said what.

```markdown
# Lee (2021): Commuting and pay

**Question:** Do long commutes pay more?

## What the paper says

> Longer commutes go with higher wages.
> We do not claim a cause. (p. 4)

In my words: in this sample, people
who travel further earn more. (p. 9)

## What I think

Skills may explain both. I would compare
people who do the same job.

## To check

- [ ] Are part-time workers included?
```

<!-- see -->

# Lee (2021): Commuting and pay

**Question:** Do long commutes pay more?

## What the paper says

> Longer commutes go with higher wages.
> We do not claim a cause. (p. 4)

In my words: in this sample, people
who travel further earn more. (p. 9)

## What I think

Skills may explain both. I would compare
people who do the same job.

## To check

- [ ] Are part-time workers included?

<!-- /see -->

## Why it works

- **`>` marks someone else’s words.** Copy them exactly. The mark does not check that the quotation is right, so go back to the page and compare.
- **The page number stands beside the claim,** not at the end of the note. You will need it when you cite the paper.
- **“In my words” separates a summary from a quotation.** A summary still needs a page number.
- **An empty line ends the quotation.** Without it, your next sentence joins the author’s words.

If you skip words inside a quotation, write `[...]` where they were.

## Common problems

**The page looks fine, but it is wrong**

| What happened | Do this |
| --- | --- |
| Your comment is part of the quotation | Put an empty line after the last `>` line |
| A quotation of two paragraphs breaks in two | Put `>` on the empty line between them as well |
| A note about significance starts with a bullet: `* p<0.10` | Write `\* p<0.10` |
| A line that starts with `2007.` becomes a numbered list | Write *In 2007, …* |

**You can see that it is wrong**

| What you see | Do this |
| --- | --- |
| `** not **` with its stars | Remove the spaces inside: `**not**` |
| Two lines run together | Leave an empty line between them |

## A quick question

A friend read the same paper and wrote: *Longer commutes raise wages. (p. 4)* Compare it with the quotation in the finished note.

<!-- quiz -->
**What is wrong with your friend’s note?**

- A mark is missing: **Not here.** The Markdown is correct. Look at the words.
- The verb says more than the paper: **Yes.** *Raise* claims a cause. The paper says only that the two go together, and adds that it does not claim a cause.
- Nothing, the page number is there: **Not quite.** A page number shows where to look. It does not make the sentence right.
<!-- /quiz -->

## Try it yourself

**1.** Repair this note. The second sentence is yours, not the author’s. The last line explains the stars in a table.

<!-- try: blockquote + p + p | Your comment is outside the quotation, and the stars are back. -->
```markdown
> Longer commutes go with higher wages.
Skills may explain both.

* p<0.10, ** p<0.05
```

<details><summary>Answer</summary>

```markdown
> Longer commutes go with higher wages.

Skills may explain both.

\* p<0.10, \*\* p<0.05
```

</details>

**2.** Take a paper you have read. Fill in the pattern in ten minutes.

**Related:** [Lists and steps](Markdown_Lists_and_Tasks.md) · [Links and images](Markdown_Links_and_Images.md)

Next · [How do I write a list or a set of steps?](Markdown_Lists_and_Tasks.md)
