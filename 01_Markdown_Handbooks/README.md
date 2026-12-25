# The older handbook in six modules

**You do not need this to learn Markdown.** Start with the [three short pages](../04_Lessons/README.md). For a Word file or a PDF, see [How do I turn my note into Word or PDF?](../04_Lessons/Markdown_Word_and_PDF.md) This page keeps the first version of the course, for people who want the longer text.

[Read all 74 sections in order](Markdown_Beginner_Handbook.md) · [Printable handbook](Markdown_Beginner_Handbook.pdf) · [Setup and editors](Markdown_Setup_and_Editors_Guide.md)

Choose a task or a module. Section numbers refer to the handbook.

<span id="go-deeper"></span>

## Other ways in

[Learn step by step](../04_Lessons/) · [Short answers by topic](../05_Topics/) · [Reference](../06_Reference/README.md) · [Examples](../07_Examples/README.md)

## Find a research task

- Read a paper · [31. Paper Reading Note Template](Markdown_Beginner_Handbook.md#31-paper-reading-note-template)
- Prepare for a seminar · [33. Seminar / Class Notes Template](Markdown_Beginner_Handbook.md#33-seminar--class-notes-template)
- Meet an advisor · [61. Research Meeting Note Template](Markdown_Beginner_Handbook.md#61-research-meeting-note-template)
- Compare papers · [35. Literature Matrix in Markdown](Markdown_Beginner_Handbook.md#35-literature-matrix-in-markdown)
- Define variables · [34. Data Dictionary in Markdown](Markdown_Beginner_Handbook.md#34-data-dictionary-in-markdown)
- Document a replication · [63. Reproducibility Notes](Markdown_Beginner_Handbook.md#63-reproducibility-notes)
- Plan an analysis · [64. Writing an Analysis Plan in Markdown](Markdown_Beginner_Handbook.md#64-writing-an-analysis-plan-in-markdown)
- Keep a log · [32. Research Log Template](Markdown_Beginner_Handbook.md#32-research-log-template)

## Module 1 · Structure and syntax

Start with the first note. A heading groups the paragraphs that follow it.

**Try it.** Change `## Evidence` to `### Evidence`. It now belongs under the previous second-level heading. Use `\#` to show a literal hash.

- [1. Markdown Is Not One Single Standard](Markdown_Beginner_Handbook.md#1-markdown-is-not-one-single-standard)
- [3. Your First Markdown File](Markdown_Beginner_Handbook.md#3-your-first-markdown-file)
- [4. Headings](Markdown_Beginner_Handbook.md#4-headings)
- [5. Paragraphs and Line Breaks](Markdown_Beginner_Handbook.md#5-paragraphs-and-line-breaks)
- [6. Bold, Italic, and Strikethrough](Markdown_Beginner_Handbook.md#6-bold-italic-and-strikethrough)
- [7. Markdown Characters You May Need to Escape](Markdown_Beginner_Handbook.md#7-markdown-characters-you-may-need-to-escape)
- [8. Inline Code: One of the Most Useful Markdown Features](Markdown_Beginner_Handbook.md#8-inline-code-one-of-the-most-useful-markdown-features)
- [10. Lists](Markdown_Beginner_Handbook.md#10-lists)
- [11. Nested Lists](Markdown_Beginner_Handbook.md#11-nested-lists)
- [12. Task Lists / Checkboxes](Markdown_Beginner_Handbook.md#12-task-lists--checkboxes)
- [15. Blockquotes](Markdown_Beginner_Handbook.md#15-blockquotes)
- [16. Horizontal Rules](Markdown_Beginner_Handbook.md#16-horizontal-rules)
- [38. Common Mistake: Using Markdown Like Microsoft Word](Markdown_Beginner_Handbook.md#38-common-mistake-using-markdown-like-microsoft-word)
- [39. Common Mistake: Too Many Heading Levels](Markdown_Beginner_Handbook.md#39-common-mistake-too-many-heading-levels)
- [40. Common Mistake: Forgetting Blank Lines Around Blocks](Markdown_Beginner_Handbook.md#40-common-mistake-forgetting-blank-lines-around-blocks)
- [43. Common Mistake: Overusing Bold](Markdown_Beginner_Handbook.md#43-common-mistake-overusing-bold)
- [44. Common Mistake: Confusing a Hyphen with a List](Markdown_Beginner_Handbook.md#44-common-mistake-confusing-a-hyphen-with-a-list)

Next · Links, images and project files · [Return to the note](../00_Start_Here/Markdown_First_Note.md)

## Module 2 · Links, images and project files

Once you can name a section, link it to another file. Paths begin at the file you are writing in.

**Try it.** From `notes/meeting.md` use `![Country comparison](../figures/chart.png)`. Move the note to the project root and drop `../`. The destination stays the same.

- [13. Links](Markdown_Beginner_Handbook.md#13-links)
- [14. Images](Markdown_Beginner_Handbook.md#14-images)
- [26. Linking to a Heading in the Same File](Markdown_Beginner_Handbook.md#26-linking-to-a-heading-in-the-same-file)
- [27. Reference-Style Links](Markdown_Beginner_Handbook.md#27-reference-style-links)
- [28. Email Addresses and URLs](Markdown_Beginner_Handbook.md#28-email-addresses-and-urls)
- [29. File Paths and Commands](Markdown_Beginner_Handbook.md#29-file-paths-and-commands)
- [48. Common Mistake: Spaces in File Names](Markdown_Beginner_Handbook.md#48-common-mistake-spaces-in-file-names)
- [60. A Practical Research File Structure](Markdown_Beginner_Handbook.md#60-a-practical-research-file-structure)

Next · Tables and code · [Return to the note](../00_Start_Here/Markdown_First_Note.md)

## Module 3 · Tables and code

Start with a list of variables. A separator row turns the first row into column headings in supporting viewers.

**Try it.** Try `| Year | Country |` above `|---:|---|`, then add `| 2007 | Canada |`. The year aligns right. For longer code, put three backticks on a line before and after it. Displaying code does not run it.

- [9. Code Blocks](Markdown_Beginner_Handbook.md#9-code-blocks)
- [17. Tables](Markdown_Beginner_Handbook.md#17-tables)
- [18. Pipe Characters Inside Tables](Markdown_Beginner_Handbook.md#18-pipe-characters-inside-tables)
- [41. Common Mistake: Broken Code Fences](Markdown_Beginner_Handbook.md#41-common-mistake-broken-code-fences)
- [42. Common Mistake: Backticks Inside Inline Code](Markdown_Beginner_Handbook.md#42-common-mistake-backticks-inside-inline-code)
- [45. Common Mistake: Markdown Tables for Complex Regression Output](Markdown_Beginner_Handbook.md#45-common-mistake-markdown-tables-for-complex-regression-output)

Next · Math and extensions · [Return to the note](../00_Start_Here/Markdown_First_Note.md)

## Module 4 · Math and extensions

After learning what a code fence protects, compare literal text and rendered notation.

**Try it.** Try `$x^2$` in a math viewer and inside backticks. The first can display x² while the second keeps the dollar signs. In a plain viewer use “x squared”. HTML comments are visible to anyone with the source.

- [19. Math in Markdown](Markdown_Beginner_Handbook.md#19-math-in-markdown)
- [20. Math: What Is Markdown and What Is LaTeX?](Markdown_Beginner_Handbook.md#20-math-what-is-markdown-and-what-is-latex)
- [21. Footnotes](Markdown_Beginner_Handbook.md#21-footnotes)
- [22. Comments That Do Not Render](Markdown_Beginner_Handbook.md#22-comments-that-do-not-render)
- [23. YAML Front Matter](Markdown_Beginner_Handbook.md#23-yaml-front-matter)
- [24. Academic Citations: Plain Markdown Does Not Standardize Them](Markdown_Beginner_Handbook.md#24-academic-citations-plain-markdown-does-not-standardize-them)
- [25. Cross-References: Also Tool-Dependent](Markdown_Beginner_Handbook.md#25-cross-references-also-tool-dependent)
- [36. Details / Collapsible Sections (HTML Extension)](Markdown_Beginner_Handbook.md#36-details--collapsible-sections-html-extension)
- [37. HTML Inside Markdown](Markdown_Beginner_Handbook.md#37-html-inside-markdown)
- [46. Common Mistake: Assuming Math Works Everywhere](Markdown_Beginner_Handbook.md#46-common-mistake-assuming-math-works-everywhere)
- [47. Common Mistake: Assuming Citation Syntax Works Everywhere](Markdown_Beginner_Handbook.md#47-common-mistake-assuming-citation-syntax-works-everywhere)

Next · Research documentation · [Return to the note](../00_Start_Here/Markdown_First_Note.md)

## Module 5 · Research documentation

Use headings and paths to help a colleague retrace a decision.

**Try it.** Replace “Cleaned data” with “Kept the 2007 rows in a new table. Original file unchanged.” Add one unresolved question. A reader can now identify the filter and the protected input.

- [30. A Good Research Project README Structure](Markdown_Beginner_Handbook.md#30-a-good-research-project-readme-structure)
- [31. Paper Reading Note Template](Markdown_Beginner_Handbook.md#31-paper-reading-note-template)
- [32. Research Log Template](Markdown_Beginner_Handbook.md#32-research-log-template)
- [33. Seminar / Class Notes Template](Markdown_Beginner_Handbook.md#33-seminar--class-notes-template)
- [34. Data Dictionary in Markdown](Markdown_Beginner_Handbook.md#34-data-dictionary-in-markdown)
- [35. Literature Matrix in Markdown](Markdown_Beginner_Handbook.md#35-literature-matrix-in-markdown)
- [50. GitHub README Habits for Research Repositories](Markdown_Beginner_Handbook.md#50-github-readme-habits-for-research-repositories)
- [51. Useful README Badges: Optional, Not Necessary](Markdown_Beginner_Handbook.md#51-useful-readme-badges-optional-not-necessary)
- [61. Research Meeting Note Template](Markdown_Beginner_Handbook.md#61-research-meeting-note-template)
- [62. A Better Way to Write TODOs](Markdown_Beginner_Handbook.md#62-a-better-way-to-write-todos)
- [63. Reproducibility Notes](Markdown_Beginner_Handbook.md#63-reproducibility-notes)
- [64. Writing an Analysis Plan in Markdown](Markdown_Beginner_Handbook.md#64-writing-an-analysis-plan-in-markdown)
- [71. Final Template: Minimal Markdown Note](Markdown_Beginner_Handbook.md#71-final-template-minimal-markdown-note)
- [72. Final Template: Paper Reading Note](Markdown_Beginner_Handbook.md#72-final-template-paper-reading-note)
- [73. Final Template: Research Project README](Markdown_Beginner_Handbook.md#73-final-template-research-project-readme)

Next · Academic workflows · [Return to the note](../00_Start_Here/Markdown_First_Note.md)

## Module 6 · Academic workflows

Bring a saved copy. Choose the tool according to who needs to read or edit the result.

**Try it.** Put the 2007 question in a notebook text cell. Keep the year filter in a separate code cell. Compare the year before running anything. For a paper, verify the caption again after generating the PDF.

- [2. Where You Can Write Markdown](Markdown_Beginner_Handbook.md#2-where-you-can-write-markdown)
- [49. Common Mistake: “final_final_v3_revised.md”](Markdown_Beginner_Handbook.md#49-common-mistake-final_final_v3_revisedmd)
- [52. Markdown + Git](Markdown_Beginner_Handbook.md#52-markdown--git)
- [53. Markdown + VS Code](Markdown_Beginner_Handbook.md#53-markdown--vs-code)
- [54. Markdown + Obsidian](Markdown_Beginner_Handbook.md#54-markdown--obsidian)
- [55. Markdown + Jupyter](Markdown_Beginner_Handbook.md#55-markdown--jupyter)
- [56. Markdown + Quarto](Markdown_Beginner_Handbook.md#56-markdown--quarto)
- [57. Markdown + Pandoc](Markdown_Beginner_Handbook.md#57-markdown--pandoc)
- [58. When to Use Markdown vs. LaTeX](Markdown_Beginner_Handbook.md#58-when-to-use-markdown-vs-latex)
- [59. When to Use Markdown vs. Word](Markdown_Beginner_Handbook.md#59-when-to-use-markdown-vs-word)
- [65. Markdown Source vs. Rendered Output: Fast Mental Model](Markdown_Beginner_Handbook.md#65-markdown-source-vs-rendered-output-fast-mental-model)
- [66. Quick Cheat Sheet: Most-Used Syntax](Markdown_Beginner_Handbook.md#66-quick-cheat-sheet-most-used-syntax)
- [67. Quick Cheat Sheet: “I Need To...”](Markdown_Beginner_Handbook.md#67-quick-cheat-sheet-i-need-to)
- [68. Quick Cheat Sheet: Common Mistakes](Markdown_Beginner_Handbook.md#68-quick-cheat-sheet-common-mistakes)
- [69. What Beginners Should Learn First](Markdown_Beginner_Handbook.md#69-what-beginners-should-learn-first)
- [70. Recommended Beginner Workflow](Markdown_Beginner_Handbook.md#70-recommended-beginner-workflow)
- [74. Final Advice](Markdown_Beginner_Handbook.md#74-final-advice)

[Return to the note](../00_Start_Here/Markdown_First_Note.md)
