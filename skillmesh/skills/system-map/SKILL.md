---
name: system-map
description: Map an existing code base once, recover its use cases from the code, and save source-linked records that later work can reuse, starting with change impact (which user actions, data and rules a change touches). Use to understand or document what a whole system or module does, or to assess the impact of a change across it; skip single code questions, small known-file edits and specifying new behavior.
---

# System Map

**Read the code once, keep what was learned, and use it to answer what a change affects.**

- The map belongs to the application's project, not to this skill.
- A record is only as good as its source line. Without one it is a guess and is marked so.
- Code shows what the system does. It does not show why, or what it should do.

## Set the boundary

- Name the application root, revision, the module or whole system in scope, and the use it is wanted for.
- Look for an existing map first. Refresh what changed instead of starting over.
- Read the source only. Write only the map, in the project's existing documentation home, or where the owner says when the source is read-only.
- Leave out dependencies, generated code, build output and secrets. Say what was left out.
- A large system: map its entry points and data shallowly, then deepen the module the current use needs.

## 1. Extract facts without a model

**Let search, parsers and language tools do the reading.**

- List entry points: screens and their actions, endpoints, jobs, commands, file imports, message and webhook receivers, database triggers.
- Link each to the code it calls and the data it reads or writes. Follow links made through strings too: routes, URLs, procedure and table names, configuration.
- Write a small script where one saves repeated reading, and run it again to refresh. Use whatever parser or language server the project already has. Install nothing without permission.
- Record what could not be followed, such as reflection, names built at run time or code held only in the database.

## 2. Recover use cases

**Treat each entry point as a candidate, then group those that serve one job.**

- Follow the path from the entry point and record actor, trigger, steps, rules, data touched, failure paths and outside effects.
- Name the use case in the users' words and keep the code's names beside it.
- Mark actor, purpose and intent as inferred until the owner or a project record confirms them.
- Behavior that looks wrong is recorded as observed, with the concern. Do not correct it in the description.
- List entry points and data writers that no use case covers. That list is the coverage gap.

Follow [record format](references/map-records.md).

## 3. Use the map

**Change impact is the first supported use.**

1. Find the changed symbol, rule, table or screen in the map.
2. Follow it outwards to callers, readers of the same data and the use cases that reach them.
   - Search the changed names directly as well. A script can miss links made through constructors, passed functions or strings.
   - Look for other code that works out the same value. A call link does not show a duplicated rule.
3. Open the source at each link that matters and confirm it. The map finds candidates; the source decides.
4. Report affected use cases, what could break, what to test, and where the map could not see.

Other findings, such as conflicting rules, data a script never creates or code nothing seems to call, are noted when met. Do not sweep for them until a task needs them. "Nothing calls it" is a lead to verify, never a reason to delete.

## Delegate to the lowest capable model

**Give each bounded job to the cheapest model that can pass its check.** Follow [model choice](references/model-choice.md) for the jobs, checks and current model names. Without delegation or a cheaper model, do the work directly; the records are the same.

## Keep it current

- Each record carries its source lines and revision.
- Before relying on a record, check whether its sources changed. Re-read the changed ones and mark records not yet rechecked as stale.
- Never refresh a date without rereading the source.

## Let other work use it

- Offer one line in the project's instructions: where `use-cases.md` is, and that it describes the code as built. Later work then finds it without this skill.
- It is a baseline for analysis, design, testing and release checks. It is not the specification: behavior found in code may be a defect.

## Hand over

Start with what the person must check, in about 100 words: the answer or what was mapped, the gaps that could change it and the inferred items that need confirmation. Then link the records. Do not repeat them.
