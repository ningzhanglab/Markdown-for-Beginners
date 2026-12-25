# How do I write a list or a set of steps?

**Short answer:** Use `- ` when the order does not matter, `1. ` when it does, and `- [ ] ` when you want to tick things off. Leave an empty line before and after the list.

*The examples are made up.*

## Copy this pattern

Replace the words in capitals. Keep only the kind you need.

```markdown
- THING
- ANOTHER THING

1. FIRST STEP
   - DETAIL OF THIS STEP
2. SECOND STEP

- [ ] OPEN TASK
- [x] FINISHED TASK
```

## The three kinds together

```markdown
Bring to the interview:

- consent form
- recorder

Prepare the data:

1. Copy the raw file.
   - Never change the original.
2. Remove duplicates.
3. Count the rows.

Still to do:

- [ ] Ask about the missing wages
- [x] Get the survey questions
```

<!-- see -->

Bring to the interview:

- consent form
- recorder

Prepare the data:

1. Copy the raw file.
   - Never change the original.
2. Remove duplicates.
3. Count the rows.

Still to do:

- [ ] Ask about the missing wages
- [x] Get the survey questions

<!-- /see -->

## Which one do I need?

| Your list | Use | Ask yourself |
| --- | --- | --- |
| Things to bring, points to remember | `- ` | Could I mix up the order? Then use this |
| Instructions, stages of an analysis | `1. ` | Must step 2 come after step 1? |
| Open tasks | `- [ ] ` | Will I tick it off? |

A step is easier to follow when it begins with an action: *Copy*, *Remove*, *Count*. Put one action in each step.

## Put something under a step

Start it under the **first letter** of the step.

- Under `1. ` that is **three** spaces.
- Under `- ` it is **two** spaces.
- Under `10. ` it is **four** spaces, because the number is longer.

Without these spaces, the text no longer belongs to the step.

```markdown
1. Remove duplicates.

   Two rows are duplicates when `id` and
   `year` are both the same.

2. Count the rows.
```

<!-- see -->

1. Remove duplicates.

   Two rows are duplicates when `id` and
   `year` are both the same.

2. Count the rows.

<!-- /see -->

## Do I have to number them myself?

Only the first number matters. After that, the program counts for you. So you can add a step in the middle without changing the rest. But check any sentence that says “see step 3”. That number does not change by itself.

Here both steps say 1:

```markdown
1. Copy the file.
1. Count the rows.
```

<!-- see -->

1. Copy the file.
1. Count the rows.

<!-- /see -->

## Common problems

**The page looks fine, but it is wrong**

| What happened | Do this |
| --- | --- |
| The paragraph after the list is part of the last item | Leave an empty line, and start the paragraph at the left edge |
| The smaller points are no longer part of their step | Use three spaces under `1. `, not two |
| “See step 3” points to the wrong step | Check it whenever you add or remove a step |

**You can see that it is wrong**

| What you see | Do this |
| --- | --- |
| The items run together in one paragraph | Leave an empty line before the list |
| `-Copy` with its dash | Add a space: `- Copy` |
| `[ ]` instead of a box | This program does not draw boxes. The list still works. To mark a task as done, change `[ ]` to `[x]` |

## Try it yourself

**1.** *Never change the original* belongs to step 1. The last sentence is not part of the list. Repair both.

<!-- try: ol:has(> li:nth-child(2)):has(> li:first-child ul) + p | One list with two steps, and a separate sentence after it. -->
```markdown
1. Copy the raw file.
  - Never change the original.
2. Count the rows.
A classmate will check the numbers.
```

<details><summary>Answer</summary>

```markdown
1. Copy the raw file.
   - Never change the original.
2. Count the rows.

A classmate will check the numbers.
```

</details>

**2.** Which kind of list would you use: (a) the variables you want to keep, (b) how to run your analysis, (c) corrections a supervisor asked for?

<details><summary>Answer</summary>

(a) bullets, because the order does not matter. (b) numbers. (c) tasks, so that you can see what is still open.

</details>

**3.** Write down how you prepared a file last week. Could someone else repeat it from your steps alone?

**Related:** [Why does my page look wrong?](Markdown_Fix_the_Page.md) · [README](Markdown_Finish_a_README.md)

Next · [How do I link to a file or show a picture?](Markdown_Links_and_Images.md)
