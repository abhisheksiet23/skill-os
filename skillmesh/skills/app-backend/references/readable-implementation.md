# Simple, readable implementation

Write for the next person reading the code: a developer returning after six years should be able to follow the business workflow without first decoding clever syntax, hidden conventions, extra structure or the framework's incidental machinery. This is a comprehension standard, not a request for tutorials or comments on every line. Preserve modern platform features when they help; explain a necessary unfamiliar mechanism at its point of use.

## Keep the structure small

- Start with straightforward algorithms, suitable data structures and sensible queries. Do not introduce avoidable repeated queries or unbounded work in the name of simplicity.
- Add caching, concurrency or other machinery for a measured bottleneck or a concrete capacity/latency constraint, and explain the tradeoff when it is not obvious.
- Keep functions and modules focused on a coherent responsibility. Extract a helper or layer when it names meaningful complexity, protects a real boundary or serves actual reuse. Reuse established project abstractions when they fit.
- Avoid both sprawling functions and fragmentation into trivial wrappers, one-use generic frameworks or speculative factories and repositories. Do not replace a long method with a maze of trivial helpers.
- Never simplify away required authorization, transaction, idempotency or failure guarantees.

## Make the code easy to scan

- Separate input preparation, guards/validation, queries, business decisions, state mutation, persistence/external effects and response construction with blank lines where those steps occur. Keep a cohesive assignment group together.
- Put early-return bodies and multi-step branches on separate indented lines. Give try, catch and finally bodies the language's normal brace style.
- Expand dense calls, constructors, records and object initializers so their arguments can be scanned.
- Use descriptive domain names and intermediate values; prefer explicit branches or loops over nested ternaries or clever chains.
- Follow the formatter, but inspect its output; formatted code may still lack breathing room.
- Make the normal path, rejection cases, recovery and side-effect order easy to trace, without having to reconstruct a large multipurpose method.
- Use guard clauses where they reduce nesting, with transaction and resource cleanup intact. Keep authorization, validation, persistence and external effects visible at the relevant boundary rather than hidden in surprising helpers.

## Keep SQL plain

- Use one statement for one question. Split a query that mixes unrelated checks; keep together the logic that only makes sense together.
- Use joins, grouping and conditions a reader can follow directly. Add a common table expression or temporary table when it names a real step or avoids repeating it, not to turn a short query into a pipeline.
- Use meaningful aliases and column names, list the columns needed, and lay out joins and conditions on separate lines.
- Comment on business meaning and non-obvious rules, not on SQL syntax.

## Make contracts discoverable

- Prefer business names such as `RequireL2Access` and `GetVisibleTickets` over `L2` and `Visible`.
- Use named request/response types at important service/API boundaries instead of anonymous shapes returned as `object`.
- Use structured values instead of delimiter-encoded fields or positional conventions that callers must reverse-engineer.
- Local query variables and obvious projections need no ceremonial types or wrappers.

## Read it back

Before finishing, read the affected workflow in execution order, including code the change did not touch where the flow passes through it. Simplify whatever requires unpacking several operations at once, tracing unnecessary indirection or deciphering names. Remove parts that have no present reason, values stored or passed around that could be derived, and checks repeated at several layers without a separate reason. Comments explain intent or a non-obvious constraint; rewrite confusing code rather than narrating it. Keep this cleanup within the requested change and rerun affected behavioral checks.

For material application work, trace one representative workflow from endpoint through permission checks, validation, state changes, persistence and response. Can the reader identify each step, why its order matters, and what happens on a retry or failure? Briefly explain approval cycles, concurrency tokens, idempotency or transaction boundaries where their business purpose is otherwise hidden. Report the path reviewed and remaining obstacles separately from passing tests. Do not claim the owner finds it readable without their feedback.
