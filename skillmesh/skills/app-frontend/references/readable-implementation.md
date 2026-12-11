# Readable implementation

**Write for the next person reading the code.**

- Prefer the simplest correct implementation that meets the actual requirements; fewer lines are not an optimization.

Use an explicit returning-reader standard: a developer returning to code after six years should be able to follow the business workflow without first decoding clever syntax, hidden conventions or framework machinery.

- Use modern features when they make the flow clearer; briefly explain necessary unfamiliar mechanisms where used.
- Avoid both line-by-line tutorial comments and unexplained tricks.

Apply these choices while implementing and reviewing the changed code:

- Make logical blocks visually distinct with blank lines between reading form/state, guards, payload construction, retry decisions, API calls, success updates and failure/recovery handling when present.
  - Keep cohesive assignments together rather than separating every statement.
  - Expand branches, callbacks, calls and object literals into indented lines; do not compress guards, catch or finally bodies onto one line.
  - In templates/JSX, expose element nesting, significant attributes, conditions and events on readable lines, with gaps between meaningful UI sections.
  - Use descriptive names and intermediate values instead of packed expressions or nested ternaries.
  - Follow the formatter but inspect the final source for breathing room; formatter success is not a spacing/readability pass.
- Keep rendering and event flow easy to trace.
  - Use explicit branches for materially different UI states and named handlers for multi-step actions.
  - Prefer straightforward derived values over synchronized duplicate state, unnecessary effects or custom hooks that hide simple local behavior.
- Keep components and functions focused on a coherent responsibility.
  - Extract a component or helper when it gives a meaningful name to complexity, isolates behavior or serves actual reuse.
  - Avoid both sprawling components and fragmentation into trivial wrappers, generic render engines or speculative configuration layers.
  - Reuse established project abstractions when they fit.
- Start with straightforward algorithms and appropriate data structures.
  - Add memoization, caching or other complexity only for a measured bottleneck or concrete performance constraint.
  - Explain the reason locally when the extra machinery would otherwise be surprising; preserve accessibility, state correctness and required performance.
- Before finishing, read the affected journey in execution order, not only the changed lines.
  - Simplify code that requires mentally unpacking several operations, tracing unnecessary indirection or deciphering names.
  - Remove state that could be derived, options nothing uses and branches for behavior the product does not support.
  - Comments explain intent or a non-obvious constraint; rewrite confusing code rather than narrating it.
  - Keep this cleanup within the requested change.

Separate login, ticket/work-item flows, uploads and administration into coherent components or modules when combining them forces a reader to understand unrelated state.

- Choose boundaries by responsibility rather than line-count quotas.
- Prefer typed form/action state and named request/response contracts over generic bags, unexplained assertions or delimiter-encoded selections.
- Expand templates as well as application code: element nesting, conditions, event handlers and error states should be visible without mentally unpacking a long line.
- Move important template decisions into clearly named logic when it improves tracing, not into generic render/configuration engines.

For material work, trace one representative user action from template and handler through payload construction, API call and success/failure recovery.

- Show why request identifiers and version tokens are retained or replaced where retries matter.
- The reader should find the relevant state and steps without navigating a multipurpose component or a chain of trivial wrappers.
- Report the path reviewed and remaining comprehension obstacles separately from build/test results; owner readability remains unverified until they review it.
