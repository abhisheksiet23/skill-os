---
name: code-navigation
description: Find and read the code a task needs in an existing project and trace its impact, using search, source reads and available semantic tools. Use for unfamiliar code, cross-file work or code questions; skip simple known-file edits and non-code research.
---

# Code Navigation

**Answer the current code question from the smallest source that answers it correctly.**

- What is read stays in the conversation and is processed again on later steps, so a broad read costs more than its first load.
- A narrow read that misses the answer costs more still.

Establish the active repository or worktree root from the task, not the plugin path. Follow project instructions and task authorization.

## Find, then read

- Search first: file lists and text search for names, routes, messages and configuration. Where results are long, list the matching files before showing matching lines.
- Read the part you need with enough around it to understand it, such as the whole function and the state it changes. Widen when something is still unclear.
- For a large document or data file, look at its headings or keys first.
- Read a whole file when it is small, when its parts cannot be understood separately, when it is an instruction to follow in full, or when the question needs all of it.
- Make each read small enough to come back complete.
  - Send independent reads together as separate calls, so each has its own output limit; do not join several files into one command.
  - If output is cut off or saved aside, read the missing part more narrowly instead of assuming what it held.
- Do not read again what is already in context unless it may have changed or has been dropped.
- Stop when the question is answered and the affected callers, consumers and rules are accounted for.

## Trace impact

**Follow definitions, callers and consumers along the affected path.**

- Text search and source reading stay necessary for routes, configuration, reflection, SQL, templates and framework wiring.
- An empty result is not proof that nothing uses the code.

**Semantic tools can separate a real reference from a text match.**

- Their presence does not establish complete coverage or replace reading the source, and the work must continue without them.
- Before using Serena, read [semantic tools](references/semantic-tools.md).

## Report

**Give the answer or the located code with its source, and name any coverage gap that affects it.**

- Someone may act on this after a hurried read. Put the answer, and any gap or assumption that could change what they do, in the first lines, about 100 words; supporting trace follows.

- Keep application facts and findings in the owning project.
- Tool failure must not block useful work.
- Count fallback and correction effort before claiming any saving.

For guidance a project loads in every session, without this skill, see [project instructions](assets/project-instructions.md). Add it only when asked to adopt or repair project instructions.
