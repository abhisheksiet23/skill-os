---
name: system-map
description: Write two readable records of an existing code base, its use cases as built and a source map showing where each one's code is and how it connects. Use to document or understand what a whole system or module does and where it lives; skip single code questions, contained fixes and deciding what the system should do.
---

# System Map

**Two records: what the system does, and where the code for it is.** They describe the code as built; only planned entries, marked as such, say what it should do.

Write `use-cases.md` and `source-map.md` in the project's documentation folder, or where the owner says when the source is read-only. Head both with the revision, date and what was left out. Without version control, save a hash of each source file beside them.

## Use cases

One file, never one per use case. Index by area first, then the entries, then the rules. The examples are invented.

```text
Orders: UC-001 Place an order, UC-002 Cancel an order

### UC-002 Cancel an order
**Who:** Customer, own orders only
**Starts:** Order page, Cancel button
1. Checks the order has not shipped.
2. Marks it cancelled and returns the stock.
3. Requests the refund.

**Otherwise:** Already shipped: refused. Refund fails: order stays cancelled.
**Rules:** R-01
**Data:** writes orders, stock_moves · reads customers · unknown: refund log

| Rule | What the code enforces | Where |
| --- | --- | --- |
| R-01 | A shipped order cannot be cancelled | orders.py:40, cancel_order.sql:12 |
```

- One use case is one goal a person or outside event achieves, not one screen or endpoint.
- **Who** is the permission the code checks. With none found: "Anyone who can reach it (no check found)".
- Plain words. Up to 5 steps and 3 refusals or failures; keep those that change money, data or access. No code names or line numbers.
- State each rule once, with every place that applies it. Calls do not link copies, so search for the values and messages.
- **Data** names every table and outside service the source map shows for that use case, and each unknown once.
- Behavior that looks wrong is described as it is, and listed as a question after the rules.

## Source map

Where the code is and how it connects. No opinions, risks or explanations.

```text
UC-002 Cancel an order
  screen    web/order.html          Cancel button     :88
  server    api/orders.py           cancel            :31
              reads customers, orders
  database  db/cancel_order.sql     cancel_order      :5
              writes orders, stock_moves
  service   services/refunds.py     request_refund    :14
              unknown: refund log
```

Under each step list what it **reads** and **writes**, including lookups made only to check something, and the reads inside procedures it calls.

Then list by folder and file: what each file holds, in a few words, and the use cases that pass through it.

## Old and new

Keep what exists, what was decided and what is planned apart.

- **As built:** the two records. A wish never edits an entry.
- **Decisions:** `decisions.md`, one line for each use case the owner has ruled on: keep, change, replace or retire, with the date. A refresh never overwrites it. A retired feature whose code remains is still reachable until removed: say so.
- **New use cases:** where they go depends on the project.
  - **Migration,** a new system replacing this one: a new file, `use-cases-next.md`, each entry naming the ids it replaces. `use-cases.md` stays the old system's record.
  - **Maintenance,** the same code carrying on: append to `use-cases.md` under the next free id, marked **Not built**. A planned change to a built use case is its own entry naming it. Once built, check the code, rewrite as built and remove the mark.

Take the project type from its records; ask when they do not say.

**Ids are permanent.** A refresh starts from the existing ids and never renumbers or reuses one.

## Get it right

- **Follow the path to stored data,** including procedures, triggers, queries and page scripts.
- **A shared name is not a link.** Identify what a call is made on. Find database objects by their definitions, not a naming pattern.
- **Unknown is not none.** Mark missing code and unfollowed links "unknown". Write "writes none" only when the path was followed to its end.
- **Build each Data line from the source map,** then compare the two. A name in one and not the other is an error.
- **Check that the line supports the statement,** not only that it exists. Check every write, permission and rule.
- Keep secrets and personal data out.

Bounded tracing or drafting may go to the lowest capable model; these checks still apply.

## Review

**Others will treat these files as the truth, so the writer does not approve them.** Give a fresh reviewer the two files and the source, not the writer's notes: a model at least as capable as the writer's, never the lowest one used for drafting. The reviewer works from the source to the files, because reading only the text misses what was left out.

1. **Missing use cases:** list the entry points independently. Each is in a use case or named as left out.
2. **Data:** trace every use case's reads and writes again and compare.
3. **Claims:** check every Who, Otherwise and rule against its code, and search for other places that apply the same rule.
4. **Report** each item as wrong, missing or unsupported, with file and line.

Fix them and have the reviewer recheck the fixes. What is still unsettled is marked **unverified** where it appears.

Head both files with the review status: who or which model reviewed, the date, the revision and what was not covered. Without an independent reviewer, write **Not independently reviewed**. An entry whose files have since changed is unverified until rechecked. A review lowers the risk of error but does not remove it: before changing money, data or access on the strength of an entry, open the cited code.

## Keep it current

**A stale record is worse than none.** Update it as part of the change that makes it stale, so code and records are committed together.

1. **Find what changed** since the revision in the header. The by-file list gives the use cases each changed file touches.
2. **Look for what that list cannot show:** new files and entry points, deleted code, and a changed rule or table used elsewhere.
3. **Retrace and review only the affected entries,** then move the revision forward. Entries not yet updated are marked unverified. Keep **Not built** entries; they have no code to check.

Nothing runs this by itself. Offer the project owner this line for `AGENTS.md` or `CLAUDE.md`, and add it only if they agree: "When you change code, update the affected entries in the system map (`use-cases.md`, `source-map.md`)." Changes made without it are caught at the next update by step 1.

## Hand over

In about 100 words: the review status, what was covered, the unknowns that could mislead and the questions for the owner. Then link the two files.
