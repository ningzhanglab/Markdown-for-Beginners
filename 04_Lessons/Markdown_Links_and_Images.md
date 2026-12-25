# How do I link to a file or show a picture?

**Short answer:** A link is `[words](address)`. A picture is the same with `!` in front. For your own files, the address starts from **the folder where the note is**.

*The files are made up.*

## Copy this pattern

```markdown
[The survey](https://example.org/q)

[My notes](notes.md)

![Pay rises with age](figures/pay.png)
```

| Part | Change it? |
| --- | --- |
| `[ ]` and `( )` | Keep them, with **no space** between `]` and `(` |
| `!` | Keep it for a picture, leave it out for a link |
| The words in `[ ]` | Yes. Say what the reader will find |
| The address in `( )` | Yes. Copy it exactly |

## Read one piece by piece

<!-- pieces -->
| Piece | What it does |
| --- | --- |
| `!` | Show the picture here. Without this mark you get a link to the picture. |
| `[Pay by age]` | A short description. People who cannot see the picture hear or read these words. |
| `(figures/` | Look in the folder called figures, beside the note. |
| `pay.png)` | The name of the picture, with its ending. |
<!-- /pieces -->

The picture appears where you put the line:

```markdown
Older workers earn more.

![Pay by age](figures/pay.png)

Source: made-up survey.
```

<!-- see -->

Older workers earn more.

![Pay by age](figures/pay.png)

Source: made-up survey.

<!-- /see -->

## Where is my file?

Suppose your folder looks like this and you are writing in `README.md`:

```text
wages-project/
  README.md
  notes.md
  figures/
    pay.png
  drafts/
    plan.md
```

| You write in | You want | Address |
| --- | --- | --- |
| `README.md` | `notes.md` | `notes.md` |
| `README.md` | the picture | `figures/pay.png` |
| `drafts/plan.md` | the picture | `../figures/pay.png` |

`../` means “go up one folder first”.

**Do not use an address that begins with your own computer,** such as `/Users/me/Desktop/pay.png` or `C:\Users\me\pay.png`. It works for you and for nobody else. It may also show your user name.

## Good words for links and pictures

| Instead of | Write | Why |
| --- | --- | --- |
| `[here](notes.md)` | `[Interview notes](notes.md)` | The reader knows where the link goes |
| `![chart](figures/pay.png)` | `![Pay rises with age](figures/pay.png)` | The words say what the picture shows |

Markdown does not number figures or write captions. Put the source in a sentence below the picture, as in the example above.

## Common problems

**It works for you, but not for others**

| What happened | Do this |
| --- | --- |
| The picture appears only on your computer | Use an address that starts from the note’s folder, and send the picture with the note |
| It breaks after you put it on GitHub | Compare capital letters: `Pay.png` and `pay.png` are different names there |
| The link opens, but only while you are signed in | Tell the reader that access is needed |

**You can see that it is wrong**

| What you see | Do this |
| --- | --- |
| `[My notes] (notes.md)` with its brackets | Remove the space |
| A link to a website does not open | Begin the address with `https://` |
| A link where the picture should be | Add `!` at the front |
| A small broken picture | Check the folder, the spelling and the ending `.png` or `.jpg` |
| The brackets show, and the file name has a space | Rename the file: `my-notes.md`. Or put `< >` around the address: `[My notes](<my notes.md>)` |

## Try it yourself

**1.** Three things are wrong. *This box shows a picture’s description, not the picture itself.*

<!-- try: p:has(a[href="notes.md"]) + p:has(a[href^="https://"]) + p:not(:has(a)) | Two links and one picture. -->
```markdown
See [my notes] (notes.md).

Data: [Survey](www.example.org)

[Pay rises with age](figures/pay.png)
```

<details><summary>Answer</summary>

```markdown
See [my notes](notes.md).

Data: [Survey](https://www.example.org)

![Pay rises with age](figures/pay.png)
```

The space is gone, the web address begins with `https://`, and the picture has its `!`.

</details>

**2.** You move `README.md` into the folder `drafts`. What happens to its picture?

<details><summary>Answer</summary>

It breaks, because the address now starts from `drafts`. Change it to `../figures/pay.png`.

</details>

**3.** Test your own note. Copy the whole folder to another place on your computer, open the note there and look at every picture.

**Related:** [What do these marks mean?](Markdown_Read_the_Marks.md) · [README](Markdown_Finish_a_README.md)

Next · [How do I make a small table or show code?](Markdown_Code_and_Tables.md)
