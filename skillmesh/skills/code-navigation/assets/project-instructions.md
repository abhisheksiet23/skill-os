# Working on code: project instruction snippet

**Skills load only when selected, so rules that every session needs belong in the project's own instructions.**

- Keep this short: it is carried in every session.
- Merge it into existing instructions, keep stricter project rules, replace the placeholders, and confirm that each intended agent loads it, either from the file that agent reads or through a pointer to this one.
- It works without an installed skill.

```markdown
## Working on code

- Make each read small enough to come back complete: separate calls for independent reads, and a narrower read when output is cut off or saved aside.
- After a change, run the tests for the changed code and what uses it, including code that reads the data it writes. Run the full suite when: <the project's conditions>.
- Run tests through <bounded test command>. It enforces a time limit, saves the full log and prints a summary. If there is none, set a limit you can wait for.
- Do not keep checking on a running test; let it finish or reach its limit. A run stopped at its limit is not complete, and a required check that did not complete has not passed.
```

**A bounded test command is what makes the limit hold when an agent forgets the rule.**

- Prefer the project's existing runner if it already enforces a limit and stops what it starts.
- Otherwise one can be made by wrapping the test command in a small runner; the `app-qa` skill, where installed, includes one to copy into the project.
- Choose the limit from recorded run times, and decide separately how a required slow suite gets run to completion.
