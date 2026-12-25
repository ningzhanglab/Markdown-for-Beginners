# What do I do with the Markdown AI gives me?

**Short answer:** Save it as a `.md` file and it is a normal note. For Word or an e-mail, copy the formatted page, not the marks. Then remove the formatting you do not need.

*The AI answer on this page is made up. You do not need an AI account to follow it.*

## Why are there stars and signs in the answer?

Many assistants write in Markdown. The chat window turns the marks into a page. When you copy the text somewhere else, you may get the marks themselves: `##`, `**`, `|`. Nothing is broken.

The same marks have the same meaning as in your own notes. If one is new to you, see [What do these marks mean?](Markdown_Read_the_Marks.md)

## Where do you want to put it?

<!-- tabs -->
**In a note**

1. Copy the answer with the copy button of the assistant. If you get no marks, ask for *the same answer as Markdown in a code block* and copy that block.
2. Paste it into a new file, such as `answer.md`.
3. Open the preview and compare it with the chat.
4. Write at the top which assistant it came from, and the date.

**In Word, Google Docs or an e-mail**

1. Select the text on the formatted page with the mouse, and copy it.
2. Paste it, and look at the headings, lists and tables.
3. If you see `##` or `**` in Google Docs, undo, right-click and choose **Paste from Markdown**. If this choice is missing, turn it on under **Tools → Preferences → Enable Markdown**.
4. For an e-mail or a form, ask the assistant for *plain text without Markdown*.
<!-- /tabs -->

### What about Word?

Some versions of Word turn the marks into formatting when you paste. Others leave them as they are. Try it with a short text first. For a long one, see [How do I turn my note into Word or PDF?](Markdown_Word_and_PDF.md)

## Make a busy answer calm again

Answers often come with too much formatting. Then nothing stands out.

| You see | Do this |
| --- | --- |
| Many main titles | Keep one `#`. Change the others to `##` |
| A heading over every paragraph | Delete most of them. Keep those you would look for later |
| Bold everywhere | Keep it for the one thing you must not miss |
| A list of long sentences | Remove the dashes and write a paragraph |
| Small pictures in front of the headings | Delete them |

Change the marks, not the words. For the words, you need the next page.

## Common problems

| What happened | Do this |
| --- | --- |
| The whole note is inside one grey block | Remove the line of three backticks at the start and the one at the end |
| Part of the answer is missing | The copy stopped early. Compare the last sentence with the chat |
| A table arrives as bars and dashes | Leave an empty line above it. If that does not help, count the cells in each row |
| A formula shows `$` or `\(` | This program does not show formulas. See [How do I write…?](../06_Reference/README.md) |
| A source looks right, but you cannot find it | Do not use it. See [how to check one sentence](https://econ101.net/ai/walkthroughs/checking.html#check-one-sentence) in the AI tutorial |

## Try it yourself

**1.** Turn this answer into a calm note: one main title, two sections, and bold only for the limit.

<!-- try: .demo-h1:not(:has(~ .demo-h1)) ~ .demo-h2 ~ p:not(:has(strong)) ~ .demo-h2 ~ p:has(strong) | One title, two sections, and the limit stands out. -->
```markdown
# Summary

# Main finding

**Longer commutes** go with
**higher wages** in **this sample**.

# Limit

**The paper does not claim a cause.**
```

<details><summary>Answer</summary>

```markdown
# Summary

## Main finding

Longer commutes go with
higher wages in this sample.

## Limit

**The paper does not claim a cause.**
```

</details>

**2.** The note looks good now. What do you still not know?

<details><summary>Answer</summary>

Whether it is right. Neat formatting tells you nothing about the content. Open the paper and compare.

</details>

Next · [Did AI change what I wrote?](Markdown_AI_Changes.md)
