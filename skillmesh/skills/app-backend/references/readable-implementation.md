# Readable implementation

Write for the next person reading the code. Prefer the simplest correct implementation that meets the actual requirements; fewer lines are not an optimization. Apply these choices while implementing and reviewing the changed code:

Use an explicit returning-reader standard: a developer returning to code after six years should be able to follow the business workflow without first decoding clever syntax, hidden conventions or the framework's incidental machinery. Preserve modern platform features when they help; explain a necessary unfamiliar mechanism at its point of use. This is a comprehension standard, not a request for tutorials or comments on every line.

- Make logical blocks visually distinct with a blank line between input preparation, guards/validation, queries, business decisions, state mutation, persistence/external effects and response construction when those steps occur.
  - Keep a cohesive assignment group together; do not insert a blank line after every statement.
  - Put early-return bodies and multi-step branches on separate indented lines.
  - Expand dense calls, constructors, records and object initializers so their arguments/properties can be scanned.
  - Give try, catch and finally bodies visible structure using the language's normal brace style.
  - Follow the formatter, but do not assume formatted code has enough breathing room; inspect its final output.
  - Use descriptive domain names and intermediate values rather than compressed expressions; prefer explicit branches or loops over nested ternaries or clever chains.
- Make the normal path, rejection cases and side-effect order easy to trace. Use guard clauses where they reduce nesting, with transaction and resource cleanup intact. Keep authorization, validation, persistence and external effects visible at the relevant boundary rather than hiding them in surprising helpers.
- Keep functions and modules focused on a coherent responsibility. Extract a helper or layer when it names meaningful complexity, protects a real boundary or serves actual reuse. Avoid both sprawling functions and fragmentation into trivial wrappers, one-use generic frameworks or speculative factories and repositories. Reuse established project abstractions when they fit.
- Start with straightforward algorithms, suitable data structures and sensible queries. Do not introduce avoidable repeated queries or unbounded work in the name of simplicity. Add caching, concurrency or other machinery for a measured bottleneck or concrete capacity/latency constraint, and explain the tradeoff when non-obvious. Never simplify away required authorization, transaction, idempotency or failure guarantees.
- Before finishing, read the changed code in execution order. Simplify code that requires mentally unpacking several operations, tracing unnecessary indirection or deciphering names. Comments explain intent or a non-obvious constraint; rewrite confusing code rather than narrating it. Keep this cleanup within the requested change and rerun affected behavioral checks.

Make the public contract and business vocabulary discoverable: prefer names such as `RequireL2Access` and `GetVisibleTickets` over `L2` and `Visible`, and named request/response types at important service/API boundaries over anonymous shapes returned as `object`.

- Use structured values instead of delimiter-encoded fields or positional conventions that callers must reverse-engineer.
- Local query variables and obvious projections need no ceremonial types or wrappers.

For material work, trace one representative workflow from endpoint through permission checks, validation, state changes, persistence and response.

- Can the reader identify each step, why its order matters, and what happens on a retry or failure without reconstructing a large multipurpose method?
- Separate coherent responsibilities where this reduces the reading burden; do not replace a long method with a maze of trivial helpers.
- Briefly explain approval cycles, concurrency tokens, idempotency or transaction boundaries where their business purpose is otherwise hidden.
- Report the path reviewed and remaining comprehension obstacles separately from passing tests.
- Do not claim the owner finds it readable without their feedback.
