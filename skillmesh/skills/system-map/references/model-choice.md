# Model choice

The lead agent plans, checks and answers. Workers do bounded jobs. Start each job on the lowest tier listed, and move up only when its check fails.

| Job | Start with | Check before accepting |
| --- | --- | --- |
| Find entry points, calls and data access | No model: search, parsers, scripts | Spot-check each link kind against source |
| Turn a question's words into the code's names | Lowest tier | The names exist in the map |
| Summarize one function or file | Lowest tier | Named symbols and data exist in it |
| Draft one use-case entry from a given path | Lowest tier | Every cited line exists and supports its statement |
| Group entry points into use cases | Middle tier | Every entry point is placed or listed as uncovered |
| Judge rules, conflicts and change impact | Lead | Confirmed in source |

## Current names

| Host | Lowest tier |
| --- | --- |
| Claude | Haiku |
| ChatGPT and Codex | Luna |
| Other | The cheapest model the host offers for bounded work |

Names change. Use the host's current model list, name the model explicitly when starting a worker, and say so if it is not available. Do not buy access or change provider or billing to get one.

## Keep the saving

- Give a worker only its job, the files or links it needs, the output format and the check.
- Have it return `path:line` for each statement, so a script can confirm the lines exist. A real line can still be misread, so sample the meaning too, more where a mistake would matter.
- If the lead has to reread everything a worker read, nothing was saved. Do that job directly.
- A job smaller than its handoff stays with the lead.
- One retry with the failure stated, then move up a tier. Do not loop.
