# How do I write…?

**Short answer:** Find what you want to do and copy the line. The first part works almost everywhere. For the second part, look at the preview in the program your reader will use.

For the marks you need every day, use the two-page sheet that shows what you type beside what you see: [Markdown cheat sheet](Markdown_Quick_Card.md).

## Works almost everywhere

### Text

| I want | Type | Watch for |
| --- | --- | --- |
| Title | `# Title` | One in each note |
| Section, smaller section | `## Data`, `### Sample` | Three levels are usually enough |
| New paragraph | an empty line | One Enter is not enough |
| New line, same paragraph | `\` at the end of the line | For an address or a poem |
| Bold, italic, both | `**a**`, `*a*`, `***a***` | No spaces inside |
| Quotation | `> exact words` | Empty line after it |
| Quotation of two paragraphs | `>` on the empty line too | Otherwise it breaks in two |
| Show a mark as it is | `\*`, `\#`, `\_` | Or use backticks |
| Line across the page | `---` | Empty line above |

More: [Read the marks](../04_Lessons/Markdown_Read_the_Marks.md) · [Reading notes](../04_Lessons/Markdown_Reading_Notes.md)

### Lists

| I want | Type | Watch for |
| --- | --- | --- |
| List | `- item` | Empty line before it |
| Steps | `1. step` | Only the first number counts |
| Smaller point in a list | two spaces, then `- item` | Under the first letter above |
| Smaller point in a step | three spaces, then `- item` | With two, the list breaks |
| Task, finished task | `- [ ] a`, `- [x] a` | Some programs show the brackets |

More: [Lists and steps](../04_Lessons/Markdown_Lists_and_Tasks.md)

### Links and pictures

| I want | Type | Watch for |
| --- | --- | --- |
| Website | `[words](https://example.org)` | No space before `(` |
| Show the address itself | `<https://example.org>` | |
| Another file | `[words](notes.md)` | Starts from the note’s folder |
| File one folder up | `[words](../notes.md)` | |
| Long address, out of the sentence | `[words][site]`, and `[site]: https://example.org` at the end | Empty line before the last line |
| File with a space in its name | `[words](<my notes.md>)` | Better: rename the file |
| Section on this page | `[words](#main-results)` | Small letters, and `-` for each space |
| Picture | `![what it shows](figures/pay.png)` | Send the picture too |

More: [Links and pictures](../04_Lessons/Markdown_Links_and_Images.md)

### Tables and code

| I want | Type | Watch for |
| --- | --- | --- |
| Table | cells between vertical bars, and `---` for each column in the second line | Same number of cells in every row |
| Column to the left, centre, right | `:---`, `:---:`, `---:` | The colon shows the side |
| Name of a file or variable | `` `wage` `` | |
| Several lines of code | three backticks above and below | Close it |
| Colours in the code | the language after the first three backticks: `python`, `r`, `stata` | Not in every program |

**Three rare cases**

- **A bar inside a table cell:** type `\|`, also inside backticks. Or use another word.
- **A backtick inside code:** put two backticks on each side, with a space after the first pair and before the last.
- **Three backticks inside a block of code:** use four above and four below.

More: [Tables and code](../04_Lessons/Markdown_Code_and_Tables.md)

## Look at the preview first

We tried these in GitHub, in VS Code and in Pandoc, a program that turns Markdown into Word or PDF. Other programs can differ.

| I want | Type | What we found |
| --- | --- | --- |
| Crossed-out text | `~~old~~` | Works in all three. *If not:* write *(removed)* |
| Formula | `$x^2$`, or on its own line between two lines of `$$` | Works in all three. *If not:* say it in words |
| Footnote | `[^1]`, and `[^1]: The note` at the end | GitHub and Pandoc only. VS Code shows a broken link. *If not:* put it in the sentence |
| Picture size | `<img src="pay.png" width="300" alt="Pay by age">` | GitHub and VS Code. In a Word file made with Pandoc, the picture disappears. *If not:* make the picture smaller first |
| Text that opens with a click | `<details>` and `<summary>` | GitHub and VS Code. *If not:* use a heading |
| Coloured note box | `> [!NOTE]` | GitHub only. *If not:* **Note:** and a sentence |
| Flow chart | a code block with the word `mermaid` | GitHub and recent VS Code. *If not:* a numbered list |
| Citation from a reference list | `[@lee2021]` | Pandoc and Quarto only, with a reference file. *If not:* *Lee (2021, p. 4)* |
| Settings at the top | `title: "Pay"` between two `---` lines | Pandoc and VS Code. GitHub may show them in another way. *If not:* leave them out |

**Two surprises on GitHub**

- `@` followed by a name can become a link to a stranger’s profile. That includes citations such as `[@lee2021]`. Put them in backticks.
- `25~35 and 45~55` crosses out the text between the two `~` signs. Write *25 to 35*.

## Hidden is not private

Text between `<!--` and `-->` does not appear on the page. **Anyone who opens the file can still read it.** Never keep names, passwords or comments about people there.

## Start from a finished note

| I want to write | Copy |
| --- | --- |
| Notes on a paper | [Reading card](../07_Examples/reading-card.md) |
| What I did today | [Research log](../07_Examples/research-log.md) |
| Notes from a meeting | [Meeting notes](../03_Markdown_Templates/README.md) |
| A page that explains a project | [Project README](../07_Examples/project-readme.md) |

## More to look up

- [Markdown cheat sheet](Markdown_Quick_Card.md), to print
- [Why doesn’t mine look right?](../00_Start_Here/Markdown_Troubleshooting.md)
- [Longer answers by topic](../05_Topics/README.md)
- [What each program shows](renderers.md)
- [Glossary](../00_Start_Here/Markdown_Glossary.md)
- [Editors](../01_Markdown_Handbooks/Markdown_Setup_and_Editors_Guide.md)
- Older versions: [handbook](../01_Markdown_Handbooks/Markdown_Beginner_Handbook.md), [simple sheet](../02_Markdown_Cheat_Sheets/Markdown_Simple_Cheat_Sheet.md), [advanced sheet](../02_Markdown_Cheat_Sheets/Markdown_Advanced_Cheat_Sheet.md)
