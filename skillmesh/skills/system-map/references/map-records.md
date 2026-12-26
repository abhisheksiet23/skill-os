# Record format

**Fewest words that keep the meaning. One fact per line. Every fact has its source.**

Use plain files in the application project. Reuse an existing documentation layout; otherwise a `system-map` folder.

| File | Holds |
| --- | --- |
| `use-cases.md` | Everything a person reads: scope, gaps and every use case |
| `links.tsv` | Extracted links for tools, one per line: `from`, `kind`, `to`, `source` |
| `extract.*` | The script that rebuilds `links.tsv`, when one was written |

Link kinds: `calls`, `reads`, `writes`, `exposes`, `includes`, `configures`. Add one only when a use needs it.

## The use-case file

One file for the mapped scope. Do not create a file per use case.

```text
# <system or module> use cases
Revision: <commit>  Checked: <date>  Left out: <what>
As built: what the code does, not what it should do.

## <area>
### <verb + object, in the users' words> [file:line]
<who>: <what happens, in one line>
Rules: <condition → result :line>; <...>
Data: reads <tables>; writes <tables>

## Gaps and concerns
- <one line each>
```

One entry, given to the worker as it stands:

- 4 lines and 50 words at most, including the heading.
- Up to 3 rules: those that change money, data or access. `:line` means the heading's file; name another file in full.
- `who` is a guess from the code unless the owner confirmed it; add `?` to it.
- Table names only. Write `writes none` when nothing is written.
- No introduction, steps, or explanation. Never fill a gap; report it under `Gaps and concerns`.

The lead or a script assembles the entries, groups them by area, merges duplicates, counts words and sends an over-long entry back once. Revise entries in place.

## Change impact report

```text
<one-line answer: how many use cases, the biggest risk>

| Use case | What changes for the user | Test | Source |

Not seen: <links the map could not follow>
```

- One row per use case, most serious first.
- Each cell 12 words at most; up to 2 sources per row.
- `Not seen`: up to 3 lines.
- Longer detail only when asked.

The lead or a script counts lines and words and sends an over-long record back once.

## Labels

- **Extracted:** read directly from source and linked to a line.
- **Inferred:** a reading of names, structure or likely intent. Say what it rests on.
- **Confirmed:** the owner or an accepted project record says so. Note who and when.
- **Stale:** a source changed and the record has not been reread.

Unmarked content is extracted. `?` marks inferred; write `stale` after the heading of an entry not rechecked.

Store no secrets, personal data or copied data values. Name the field, not its content.
