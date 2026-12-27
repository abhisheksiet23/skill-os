# Portfolio

**Decide which projects get the owner's time and the AI budget, and keep each project's detail where it already lives.**

A portfolio is a set of projects the owner wants judged together. An owner may have several, each with its own folder and record. The record, review report and write boundary below replace the single-project ones; how to read evidence, forecast and report honestly stays the same.

## The portfolio record
`PORTFOLIO.md` in the portfolio's own folder. Projects may sit inside or beside that folder; record each path relative to it and do not move a project to tidy the layout. Keep only what no single project owns:

- **Outcome:** what the projects are for, together, and how the owner will know.
- **Projects:** name, path, its part in the outcome, state (active, waiting, parked, finished), link to its own record. Say when it has none.
- **Priority:** an order, with the reason for each place.
- **Capacity:** the owner's hours a week, the AI budget, the split between projects, and how many can be active at once.
- **Links:** which project needs what from which, and by when. Include anything shared, such as a database, sign-in or release.
- **Cross-project RAIDD, to-dos and decisions**, and a **review log**.

Do not copy a project's status, to-dos or risks into it; link to them. A copy goes stale and then competes with the source.

Priority, capacity, states and membership are the owner's. Propose a figure or order, label it proposed until they agree, and claim no slip against it.

## Setting one up
Read each candidate project's overview and current record. Propose the membership and ask about folders that look like trials, copies or empty shells. A missing project record is a finding, not a reason to create one during setup. Leave unknown values unknown.

## A portfolio review
1. **Actuals per project, before its status notes.** For each path, run `python scripts/unsaved.py <path>` and `python scripts/time_spent.py <path>`, then check git history and the project's record. Time logs miss chats started in the portfolio folder or on other machines; say how much of the history they cover.
2. **Where each stands:** position, next step, what it waits on, and how old the evidence is. Go deeper into a project only when the answer could change the order; a full review of one project is a separate request.
3. **Across projects:** broken or approaching links, projects that contradict each other, shared things two of them change, and the same owner hours promised twice.
4. **Capacity:** owner time each active project needs against what exists. When it does not fit, say which to pause or stop. Do not spread the shortfall evenly.
5. **Forecast:** by project from its own evidence, and for the portfolio from the chain that sets the date. Do not add up figures where some are unknown and present a total.

## The report
**At most 400 words. Begin with the verdict.** The first block stands alone in 100 words or fewer: work that could be lost; whether the portfolio is on track; the one project to work on now; at most three decisions, each with your recommendation.

Then a table of projects (priority, state, next step, waiting on), the cross-project risks that matter most, what was not checked, and what you updated. Name projects and work in plain words.

## Authority
A portfolio review may read its member projects and write only inside the portfolio folder. It does not edit, commit or move anything in a project. What a project's record should change goes in the portfolio to-dos under that project's name, to be done in that project; remove it once the project has it. Do not carry one project's facts, secrets or data into another.
