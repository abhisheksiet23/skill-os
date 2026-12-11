# Release readiness and operator steps

**Proof belongs to one candidate, one environment and one scope.**

- A partial release must be a coherent, authorized subset.
- One passing piece does not prove the combined change.
- When the candidate changes, the affected evidence no longer counts.

## Write steps an operator can execute

**Every step that changes something or can fail answers four questions:** what must be true first, exactly what to do, what should be seen, and when to stop or recover.

- Use this project's real commands, paths and authorized mechanism.
- State shared prerequisites once. Trivial steps need no row.
- An unknown value is a named input with a way to get it, never a plausible invented default.
- In preparation-only work, write the procedure and run nothing restricted.

| Stage | Prerequisite and action to make concrete | Expected observation | Stop or recover |
| --- | --- | --- | --- |
| Preflight | Verify destination identity, live baseline and schema, artifact checksum and available backup or recovery | Everything matches the supported upgrade path | Mismatch: stop before changing anything and reconcile the real target |
| Quiesce and migrate | Name every writer to drain or stop, and the exact reviewed script and client settings | Writers are stopped; target schema and verification queries match | Error or partial run: keep the output, inspect history and data before any rerun |
| Cut over | Name the staged release path, configuration source and the switch or start action | Destination reports the intended candidate and starts without compatibility errors | Startup failure: return to the prior release only if current schema and data still work with it |
| Smoke and close | Name the test identity, a concrete read and write journey, expected results and cleanup | User behavior and affected workers succeed with destination configuration | Failed or unknown outcome: reconcile before retrying; follow the assessed recovery route |

**"Deploy and check logs; roll back if needed" cannot be executed.**

- Give the old and new physical paths, the exact stop and start method, the expected version endpoint value and a smoke action with its expected result.
- Say when switching back is unsafe, for example after a schema contraction (removing or narrowing what the old version needs).
- Recovery may need a forward fix or a coordinated restore of data and files. Name that; a folder switch does not reverse everything.
- Validate the procedure with available tools and artifacts, within authority. Mark host or database steps not yet run as pending.

## Check compatibility before running

**Reverting code does not reverse a destructive migration.**

For a migration, establish:

- affected data;
- supported application and schema versions;
- expected duration;
- backup and restore, or forward recovery;
- checks on representative existing data.

For old and new running together:

- Verify routing and authentication and authorization boundaries, consumers that remain and which side owns each write.
- Show old readers still work after new writes, or expand compatibly and test reconciliation.
- Rolling back routing does not undo data or external effects.

## Verify the result and recover deliberately

**Build success, command success and working live behavior are three different things.**

- Define critical smoke checks and visible failure signals for the destination's actual configuration.
- After an interruption or unclear remote response, inspect before retrying.
- Let observations limit recovery. Do not keep deploying or migrating into an unknown state.

**Record what actually shipped.**

- Only verified shipped behavior becomes current product knowledge.
- Keep decisions and evidence in the existing change history, link large artifacts and leave an exact next action for pending work.
- Keep sanitized commands and configuration locations only where they help the next person. Never store secret values.
