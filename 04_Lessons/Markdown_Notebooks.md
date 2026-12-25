# How do I write text in Jupyter or Colab?

**Short answer:** A notebook has two kinds of cells. A **code cell** runs. A **text cell** explains, and it uses Markdown. Change the kind of cell first, then write as in any note.

*The survey is made up.*

## Make a text cell

<!-- tabs -->
**Jupyter**

1. Click to the left of an empty cell, so that you do not see a cursor in it.
2. Press **M**. The cell is now a text cell. In Jupyter it is called *Markdown*.
3. Press **Enter** and write your text.
4. Press **Shift+Enter** to see the page.

To change the text later, double-click it. To make it a code cell again, click to its left and press **Y**.

**Colab**

1. Move the mouse below a cell and choose **Text**.
2. Write your text. The preview appears beside or below it.
3. Click outside the cell to finish.

To change the text later, double-click it.
<!-- /tabs -->

In **VS Code**, a notebook works like Jupyter: **M** for text, **Y** for code.

## What to write

Put one text cell before a step and one after it.

**Before: what this step does, and why**

```markdown
## Remove missing wages

`-99` means that a person gave no answer.
We leave these rows out of the average.
```

**After: what you found**

```markdown
The average wage is 21.09 dollars.

- 21 of 267 people did not answer.
- We do not know whether they earn less.
```

| Part of the notebook | The question it answers |
| --- | --- |
| First cell | What is this about? Where are the data from? |
| Before a step | What happens now, and why? |
| After a result | What does it say? What does it not say? |
| Last cell | What did we learn, and what is still open? |

Do not repeat the code in words. *This line calculates the mean* helps nobody. *We use the median, because a few wages are very high* does.

## The number in your text does not change

You write *The average wage is 21.09 dollars.* Later you correct the data and run everything again. The result below the code changes. **Your sentence does not.**

So, before you share a notebook:

1. Run all cells from top to bottom.
2. Compare every number in the text with the result beside it.

## Formulas

Jupyter and Colab show formulas between dollar signs:

```markdown
We estimate $w = a + b t$.
```

If you write about prices, look at the preview. Two dollar signs in one paragraph can turn the words between them into a formula. Write `\$5`, or *5 dollars*.

## Common problems

| What happened | Do this |
| --- | --- |
| Red error text after you wrote a sentence | It was a code cell. Change it to a text cell and run it again |
| You see `##` and `**` | The cell is still open. Press **Shift+Enter** |
| Pressing **M** types the letter m | You are inside the cell. Press **Esc** first |
| A picture is missing for others | The picture is a separate file. Send it too |
| The text says 21.09, the result says 20.84 | The text is old. Check which data you used, then correct it |

## A quick question

<!-- quiz -->
**You calculated the median wage. Which sentence helps the reader most?**

- The next line calculates the median.: **Not quite.** The code already says that.
- We use the median, because a few very high wages pull the average up.: **Yes.** It gives a reason, which the code cannot show.
- The result is interesting.: **Not quite.** Say what it shows.
<!-- /quiz -->

## Try it yourself

Open a notebook you wrote some weeks ago. Read only the text cells. Can you still follow what you did?

**Related:** the Python tutorial shows how to run code in a notebook. · [Tables and code](Markdown_Code_and_Tables.md)

Next · [How do I turn my note into Word or PDF?](Markdown_Word_and_PDF.md)
