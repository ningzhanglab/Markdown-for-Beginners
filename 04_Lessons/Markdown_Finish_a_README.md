# How do I write a README that others can follow?

**Short answer:** A README is a note that explains a folder. Someone who opens it should learn what the project is, where the data came from, and what to do first. That someone is often you, a year later.

*The project is made up.*

You already know every mark you need. This page puts them together.

## Copy this pattern

Save it as `README.md` in the main folder of your project. Replace the words in capitals.

```markdown
# PROJECT TITLE

QUESTION IN ONE SENTENCE

## Files

| File | What it is |
|---|---|
| `FILE` | WHAT IT IS |

## Data

- Source: WHERE IT CAME FROM
- Downloaded: DATE
- One row is: ONE WHAT?
- Changed: WHAT YOU CHANGED, AND WHY

## How to repeat it

1. FIRST STEP
2. SECOND STEP

You should get: RESULT TO COMPARE

## Not finished

- [ ] WHAT IS OPEN
```

## A finished README

```markdown
# Commuting and pay

Do people who travel further to work
earn more?

## Files

| File | What it is |
|---|---|
| `data/survey.csv` | Raw. Do not edit |
| `clean.py` | Makes `data/clean.csv` |
| `chart.py` | Makes the chart |
| `notes.md` | Reading notes |

## Data

- Source: city travel survey, 2023,
  see [its website](https://example.org)
- Downloaded: 5 March 2026
- One row is: one worker
- Changed: removed 21 of 267 rows,
  because the wage was missing (`-99`)

## How to repeat it

1. Run `clean.py`.
2. Run `chart.py`.

You should get: 246 rows in
`data/clean.csv`, and this chart.

![Pay by travel time](figures/trip.png)

## Not finished

- [ ] Compare people in the same job
```

<!-- see -->

# Commuting and pay

Do people who travel further to work
earn more?

## Files

| File | What it is |
|---|---|
| `data/survey.csv` | Raw. Do not edit |
| `clean.py` | Makes `data/clean.csv` |
| `chart.py` | Makes the chart |
| `notes.md` | Reading notes |

## Data

- Source: city travel survey, 2023,
  see [its website](https://example.org)
- Downloaded: 5 March 2026
- One row is: one worker
- Changed: removed 21 of 267 rows,
  because the wage was missing (`-99`)

## How to repeat it

1. Run `clean.py`.
2. Run `chart.py`.

You should get: 246 rows in
`data/clean.csv`, and this chart.

![Pay by travel time](figures/trip.png)

## Not finished

- [ ] Compare people in the same job

<!-- /see -->

## Five questions a README answers

| Question | A weak answer | A useful answer |
| --- | --- | --- |
| What is this? | My project | Do people who travel further to work earn more? |
| Where did the data come from? | The internet | City travel survey 2023, downloaded 5 March 2026 |
| What did you change? | The data was cleaned | Removed 21 of 267 rows, because the wage was missing |
| What do I do first? | Run the code | Run `clean.py`, then `chart.py` |
| How do I know it worked? | *no answer* | `data/clean.csv` has 246 rows |

The weak answers are not wrong. They just do not help anyone repeat the work.

## Before you share the folder

1. **Look at the preview.** Is every table, list and picture as you meant it?
2. **Click every link.**
3. **Compare the numbers.** Does 267 − 21 give 246, and is that what the file has?
4. **Read the file names** in the README and in the folder. Are they the same?
5. **Look for private information:** names, addresses, passwords, and data you are not allowed to share. Check the other files too, not only the README.

## Common problems

| What happened | Do this |
| --- | --- |
| It says “cleaned”, but not how | Write what you removed, how many rows and why |
| The README describes an older version | Update it when you change a file, not at the end |
| Others cannot find the data | Say where to get it, or say that it cannot be shared |
| Unfinished work looks finished | Keep a *Not finished* section |
| It is three pages long | Keep the start short and link to other notes |

## Try it yourself

**1.** A classmate gives you a folder with this README. What do you still have to ask?

```markdown
# Final project

The data was cleaned. Run the code
to get the results.

- data2.csv
- new_code.py
```

<details><summary>Answer</summary>

At least five things: what the question is, where the data came from, what “cleaned” means, whether the original file still exists, and what result to expect. The Markdown has no mistakes at all.

</details>

**2.** **Write a README for one of your own projects, without help from AI.** Then ask someone to read only that file and tell you what they would do first.

If they can start without asking you, **you know enough Markdown for everyday work.** Come back when you need something more.

## What next?

- If a note must work in another program, go on to [Why does my note look different?](Markdown_Other_Programs.md)
- To keep versions of the folder or work on it with others, use the GitHub tutorial.
- To look something up: [How do I write…?](../06_Reference/README.md), [Why doesn’t mine look right?](../00_Start_Here/Markdown_Troubleshooting.md) or [Markdown cheat sheet](../06_Reference/Markdown_Quick_Card.md).
