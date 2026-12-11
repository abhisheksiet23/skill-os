# Semantic tools (Serena)

Work with existing tools when Serena is unavailable.

## Before activation
- Inspect existing `.serena/project.yml` and `project.local.yml` when present for activation commands, language settings and ignored paths.
- Do not execute an unexpected activation command merely to enable navigation.
- Activation may create provider configuration or caches in a writable project.
- Respect review-only or no-write scope: use search if activation would write outside the allowed boundary.

## Bind and check
- Read Serena's initial instructions when exposed, pass its supplied session ID when activating the absolute project root, and confirm the root with `get_current_config`.
- For each language relevant to the change, validate a known definition and, when the question depends on relationships, a known caller or reference before relying on semantic coverage.
- One working language does not establish another's readiness. Do not probe unrelated languages or repeat valid checks for an unchanged binding and configuration.
- Activation may return before language-server initialization finishes.
- Warm a newly installed backend before simultaneous cold activations, which can collide while extracting shared dependencies.
- Recheck the root after a project switch. Do not share a mutable active-project server between unrelated sessions.

## Query
- Use overviews to locate symbols, fetch relevant bodies, then references or implementations to trace impact.
- Scope queries by file or subtree where practical.
- Serena's reported line numbers are zero-based; verify and convert them for one-based source citations.

## Gaps and repair
- Distinguish configured languages from those loaded by the active provider process.
- After a project-local configuration repair, verify the affected lookup in the active process. A saved file or successful reactivation alone is not proof that settings reloaded.
- If the active process keeps old settings, use the host-supported refresh or a fresh task-owned provider process within authorization, then recheck binding and the affected definition or relationship.
  - Do not terminate another chat's provider.
- Dependency installation or application framework changes need their own task authorization; navigation readiness does not supply it.
- If refresh or repair is unavailable or outside scope, continue with source search and report the specific semantic gap.
- An empty response is not proof of no usages.
  - Check initialization, language support, dependencies and ignore rules.
- Use `rg` and file reads for unsupported paths, routes, configuration, reflection, SQL and framework relationships.
- For Angular, verify template relationships separately; the language server needs resolvable Angular dependencies. For C#, verify backend and runtime compatibility without changing the application's target framework.

This bundle exposes navigation, not Serena editing, shell execution or memory management. Continue the authorized task through ordinary tools.
