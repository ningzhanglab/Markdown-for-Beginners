# Read research instructions

*Older lesson.* The current page is [Did AI change what I wrote?](../04_Lessons/Markdown_AI_Changes.md)

A collaborator asks you to tidy a README, the file that explains a project. First find the instructions you need to preserve.

## Original

```markdown
# Country comparison

## Data

- Use the 2007 sample.
- Do not edit the raw data.

## Files

- `notes.md` contains the research question.
- `figures/` holds the charts.
```

The top heading names the project. Under **Data**, both bullets are requirements. Under **Files**, the backticks show literal names. A folder groups related files. The slash in `figures/` marks a folder here.

## Suggested edit · teaching simulation

An AI assistant asked to tidy the Data section returns this shorter version.

```markdown
## Data

- Use the **2007** sample.
```

The year is easier to spot, but “Do not edit the raw data” disappeared. Someone following this version could overwrite the only original copy. Keep the emphasis and restore the instruction.

```markdown
## Data

- Use the **2007** sample.
- Do not edit the raw data.
```

## Try it yourself

Read the list aloud without its formatting. Check each number, filename and restriction against the original. For an optional explanation, give an approved excerpt to your own AI tool and ask:

> Explain each heading and list. Preserve every instruction and all numbers.

Naming a file in chat does not establish that the assistant read it. Compare its answer with your copy. The GitHub course shows how to review exactly which lines changed.

[Next · Save and reopen](Markdown_Save_Your_Note.md) · [Previous · Organize your notes](Markdown_Organize_Notes.md)
