# Do I need to install Markdown?

**Short answer:** No. Markdown is a way of writing, not a program. What you may want to install is an **editor**: a program where you write the text and see the result.

**Why bother?** AI assistants, research folders and notebooks all use Markdown. You need to read it and check it, even when something else writes it. [More reasons](../README.md)

## Try it here first

There is nothing to install. Change `Reading note` to `Seminar note` and watch the other side.

<!-- try -->
```markdown
# Reading note

Is life longer in richer countries?

- Find the chart for **2007**
```

What you type is the **source**. The formatted version is the **preview**. They are two views of the same note.

This box does not save your work. To keep a note, use an editor on your own computer.

## Set up your computer

We use **VS Code**. It is free, works on Mac and Windows, and has a Markdown preview built in. *Already have it, for example from the Python tutorial?* Go to Step 2.

### Step 1. Install VS Code

<!-- tabs -->
**Mac**

1. Open the [download page](https://code.visualstudio.com/download) and choose the Mac version.
2. Open the downloaded file.
3. Drag **Visual Studio Code** into your **Applications** folder.
4. Open it from there.

**Windows**

1. Open the [download page](https://code.visualstudio.com/download) and choose the Windows version. The **User Installer** does not need an administrator.
2. Open the downloaded file and follow the steps.
3. Open **Visual Studio Code** from the Start menu.
<!-- /tabs -->

**You should see** the VS Code window. You can skip any offer to sign in or add extensions. You need neither for Markdown.

### Step 2. Make a folder for your notes

1. Create a folder called `my-notes` somewhere easy to find, such as Documents.
2. In VS Code, choose **File → Open Folder** and select it.
3. If VS Code asks whether you trust the authors, choose **Yes**. You made this folder yourself.

**You should see** the folder name in the list on the left.

### Step 3. Write three lines

1. Move the mouse over the folder name and click the **New File** icon beside it.
2. Type `notes.md` and press Enter. The ending `.md` says that this is a Markdown file.
3. Copy this into the empty page:

```markdown
# Reading note

Is life longer in richer countries?
```

Then save with **Cmd+S** on a Mac or **Ctrl+S** on Windows.

### Step 4. Open the preview

Click **Open Preview to the Side** at the top right. Or press **Cmd+K** and then **V** on a Mac, **Ctrl+K** and then **V** on Windows.

**You should see** your text on the left and a large title on the right, without the `#`. Change a word on the left and the right side follows.

### Step 5. Check that you can find it again

Quit VS Code. Open it again, open the folder `my-notes` and click `notes.md`. Your three lines should still be there.

**That is the whole setup.** You do not need any extra extension.

<details><summary>I cannot install software, or I want another editor</summary>

| Editor | Install? | Good for | Keep in mind |
| --- | --- | --- | --- |
| Notepad (Windows) or TextEdit (Mac) | No, already there | Writing a quick note | You may not see a preview. In TextEdit, choose **Format → Make Plain Text** first |
| GitHub website | No, but you need an account | Files in a GitHub project | Check who can see the project before you write anything private |
| Obsidian | Yes | Many notes that link to each other | Some of its marks work only in Obsidian |
| Typora | Yes, and you pay for it | Writing without a separate preview | You see the marks less often, so problems are easier to miss |

All of them can open the same `.md` file, so you can change your mind later.

</details>

## When is something else better?

- **Word:** your co-authors need tracked changes, or the page layout must be exact.
- **LaTeX:** you are writing a paper with many equations and complicated tables.
- **Markdown:** notes, instructions, project descriptions and text beside code.

## Common problems

| You see | Do this |
| --- | --- |
| Many programs when you search for “Markdown download” | They are all editors. One is enough |
| Only plain text with `#` signs | You are looking at the source. Open the preview |
| No preview button | The file has no `.md` ending. Rename it to `notes.md` |
| `notes.md.txt` | Show file name extensions on your computer, then remove the last `.txt` |
| An empty list on the left | Choose **File → Open Folder** and select `my-notes` again |
| “You need permission to install” | Use the box on this page for now, or ask your IT support |

## Try it yourself

**1.** In `notes.md`, change `#` to `##`. What happens to the title?

<details><summary>Answer</summary>

It gets smaller. One `#` is the main title, two are a section inside it.

</details>

**2.** Delete the space after `#`. What do you see in the preview?

<details><summary>Answer</summary>

`#Reading note` appears as ordinary text. The mark works only with a space after it. Put the space back.

</details>

Next · [What do these marks mean?](Markdown_Read_the_Marks.md)
