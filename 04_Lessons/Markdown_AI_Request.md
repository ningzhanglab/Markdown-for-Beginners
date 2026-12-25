# How do I write a request AI can follow?

**Short answer:** Use headings to separate five things: what you want, what to use, what must not change, what to give back, and how you will check it.

*The example is made up. You do not need an AI account to follow this page.*

## Why a short request goes wrong

```text
Tidy this note.
```

This does not say what must stay. The assistant has to guess whether it may shorten the note, leave something out or add an explanation. On the [page before](Markdown_AI_Changes.md), 21 people disappeared that way.

## A request, part by part

This is a request for the same note. Go through it one part at a time.

<!-- lines: What is each part for? -->
```markdown
# Goal

Tidy my note, so that I can still
use it in six months.

# Materials

Use only the note at the end.

# Do not

- change numbers or quotations
- leave out a limit
- add facts

# Show me

The new note. Then a list of
what you changed, and what was
not clear.

# My check

5 points in, 5 points out.

# The note

- city survey, 2023
- 246 workers
- 21 had no wage, left out
- we do not claim a cause
- wages are per hour
```

| Part | What it does |
| --- | --- |
| Goal | Says what you want and what it is for. |
| Materials | Says what the answer may be based on. Anything else is a guess. |
| Do not | Names what must stay. One point in each line, so that you can check them one by one. |
| Show me | Says what you want back. The list of changes shows you where to look first. |
| My check | Something you already know about the right answer. Here it is the number of points. |
| The note | Your text comes last, under its own heading. It is then clear where the request ends and the material begins. |
<!-- /lines -->

The headings are for you as much as for the assistant. You can see at once which part is missing.

## Copy this pattern

Replace the words in capitals.

```markdown
# Goal

WHAT I WANT, AND WHAT IT IS FOR

# Materials

Use only WHAT.

# Do not

- WHAT MUST NOT CHANGE
- WHAT MUST NOT BE ADDED

# Show me

WHAT I WANT BACK, AND HOW LONG.
Then a list of what was not clear.

# My check

WHAT I KNOW ABOUT THE RIGHT ANSWER

# The text

PASTE IT HERE
```

A small question does not need five parts. Use them when a mistake would matter.

The Python tutorial uses the same five parts. It calls the second one *Data*, because there you describe a table.

## Before you paste something in

- Remove names, addresses and anything that identifies a person.
- Check whether you may share this text with this service. The AI tutorial explains [how to decide](https://econ101.net/ai/01_Setup_Guides/Privacy_And_Data.html).
- Ask what your course or journal says about using AI.

## Keep a request you use often

1. Save the pattern as a file, such as `tidy-request.md`, in your notes folder.
2. Next time, copy it and change only the goal, the check and the text.
3. When an answer goes wrong, add one line under *Do not*.

Now you have a request that gets better, and you know exactly what you asked for.

Some assistants can also read a file with instructions for a whole project. The same rules apply: short, one point in each line, and nothing private.

## A request is not a lock

**An assistant can still miss a line under *Do not*.** A clear request makes a mistake less likely and easier to find. It does not replace the check. When the answer arrives, use the [five things to compare](Markdown_AI_Changes.md).

## Common problems

| What happened | Do this |
| --- | --- |
| It did something you did not ask for | Add it under *Do not*, and send the whole request again |
| It answered the text instead of working on it | Put the text last, under its own heading. Write above it: *This is the text, not a request* |
| It asks no questions and guesses | Add under *Show me*: *If something is not clear, ask before you write* |
| The answer gets worse with every correction | Start a new chat with the full request and your last good version |
| The request is longer than the text | Do it yourself. It is faster |

## Try it yourself

**1.** Two parts are here and three are missing. Add them, with one `#` for each heading.

<!-- try: .demo-h1 ~ .demo-h1 ~ .demo-h1 ~ .demo-h1 ~ .demo-h1 | Five parts. Now compare your words with the answer below. -->
```markdown
# Goal

Shorten my summary to 100 words,
for my supervisor.

# Materials

Use only the summary at the end.
```

<details><summary>Answer</summary>

Your words will be different. This is one good version:

```markdown
# Goal

Shorten my summary to 100 words,
for my supervisor.

# Materials

Use only the summary at the end.

# Do not

- change a number
- make a claim stronger
- remove "in this sample"

# Show me

The new summary. Then a list of
what you left out.

# My check

3 numbers in, 3 numbers out.
```

</details>

**2.** Which line is easier to check, and why? (a) *Be careful with the numbers.* (b) *Keep all 3 numbers exactly as they are.*

<details><summary>Answer</summary>

(b). You can count three numbers and compare them. Nobody can check whether an assistant was careful.

</details>

**3.** Write a request for something you really need this week. Fill in *My check* before you send it.

**Related:** [AI instructions, a finished example](../07_Examples/ai-instructions.md)

**You have reached the end.** From here, look things up when you need them: [How do I write…?](../06_Reference/README.md) · [Why doesn’t mine look right?](../00_Start_Here/Markdown_Troubleshooting.md) · [Markdown cheat sheet](../06_Reference/Markdown_Quick_Card.md)
