# Data dictionary

Say what each column means, its unit and how missing values are marked.

<!-- example: data-dictionary -->

[Finished example](files/data-dictionary-filled.md) · [Blank copy](files/data-dictionary-blank.md)

## A common mistake

```text
| wage | money |
```

No unit and no missing code invites averaging -99 as a wage.

```text
| wage | Hourly wage | USD per hour | -99 |
```
