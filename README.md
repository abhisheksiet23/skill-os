# Skill OS (SkillMesh)

Skill OS and SkillMesh are names for the same product: a library of independently usable skills for Abhishek's business, naming, website and software-engineering practices, packaged as a Codex plugin, with a builder for a Claude plugin package. We bootstrap it by using its own skills to analyze, design, implement and verify improvements to that same product.

The agent selects relevant methods to assess product opportunities, make authorized changes and verify their outcomes. The [evolution policy](EVOLUTION.md#improve-incrementally) governs proportionate validation, direct improvement and learning through use.

For project maintenance, retrieve only the record needed for the question:

| Record | Owns |
| --- | --- |
| [Opportunity roadmap](docs/opportunity-roadmap.md) | Proposed product work and eligible observations |
| [Tooling roadmap](docs/tooling-roadmap.md) | Unresolved tooling work and conditional maintenance |
| [Product contracts](docs/product-improvement-use-cases.md) | Standing use cases, authority and open evidence gaps |
| [Lessons learned](docs/lessons-learned.md) | Retained conclusions and implemented/parked decisions |
| [Environmental factors](docs/environmental-factors.md) | Host, dependencies, permissions and measurement constraints |
| [Current checkpoint](docs/toolkit-session-assessments.md) | Continuation state and latest session assessment |

## Three responsibilities

| Layer | Owns |
| --- | --- |
| Agent | Objective, expertise selection, synthesis, sequencing and stopping |
| Skills | Reusable methods, preferences and lessons |
| Project | Facts, constraints, decisions, artifacts, code and observed evidence |

Skills may recommend named expertise with a concrete reason, but never invoke other skills. Even for a user-requested sequence, the agent executes it. Native descriptions provide discovery; [SKILLS.md](SKILLS.md) is a human review aid, not a routing database. No registry, blackboard, state engine, dependency graph or orchestration runtime is included.

## Layout

```text
skill-os/
  skillmesh/                   Installable plugin; folder matches its identifier
    plugin.json               Portable plugin manifest
    mcp.json                  Bundled Serena connection
    .codex-plugin/plugin.json Compatibility overlay
    serena/                   Provider launch settings
    skills/<name>/SKILL.md
    skills/<name>/references/  Optional detail local to the owning skill
  SKILLS.md                   Human-readable inventory
  docs/                       Current policy, provenance and migration
  guidelines/                 Draft house guidelines for review; no skill reads them
  evals/                      Scenarios, fixtures and evaluation guidance
  scripts/                    Validation and migration, not agent routing
```

The nested `skillmesh/` folder preserves the workspace name while giving the plugin its proper identifier. Author here; installed copies are deployment artifacts. Projects need neither a copied library nor a new documentation tree.

## Use

Ask for the outcome normally. The agent selects expertise from descriptions; explicitly select a skill when you want its method. Installation exposes individual skills rather than loading the entire library for every task.

Examples:

- Review this API change against the ticket; findings only.
- Design pricing options with unvalidated willingness to pay explicit.
- Improve this contact journey using the existing design.
- Investigate this business idea; stop when more analysis would not change the decision.

Every skill accepts adequate project evidence regardless of its author. No previous invocation, phase ledger, preferred framework or in-app wiki is required. Material design, data and release risks still need real decisions and proof.

## Application artifacts

`app-analyze` produces separate documents for analysis-and-specification work, sized to the work: an owner brief (outcome, success measure, release cut and the ranked decision register), analysis findings and a use-case specification, with a shared product-rules document only for multi-module or multi-decider work. The brief owns decisions and gaps; findings explain the problem, evidence, risks and current/target differences; the specification owns detailed observable behavior, rules, flow acceptance and links to the decisions. Explicit analysis-only, specification-only and review-only requests retain their scope. `app-design` (formerly `app-solution-design`) produces the separate technical design.

| Consumer | Primary use of the use-case specification |
| --- | --- |
| Technical design | Trace flows and required guarantees to components, interfaces and enforcement |
| Prototype and frontend | Select journeys, interaction states, alternatives and completion outcomes; owner-brief decisions marked "on defaults" keep the prototype provisional |
| Backend | Implement rules, access/data scope, mutations and failure behavior |
| QA | Map flows and applicable constraints to executed acceptance evidence |
| Delivery | Select release scope and smoke outcomes alongside QA/operator evidence |
| Project management | Form outcome increments and relate blockers/progress to current proof |

Consumers retrieve analysis selectively for rationale, evidence conflicts and unresolved choices. They accept adequate equivalent requirements without requiring these filenames or an earlier skill invocation. Flow status does not establish approval, verification or release authority by itself.

## Automatic project context

For projects adopting automatic maintenance, [project-context](skillmesh/skills/project-context/SKILL.md) maintains project-owned records and a concise assessment at each work-period closeout, pause or handoff. Adapt its [portable instruction snippet](skillmesh/skills/project-context/assets/project-instructions.md) to the project's existing map so another agent/device can follow the same rule. Keep accepted decisions, provisional assumptions, candidate-bound evidence and separate workstream checkpoints in the project; retrieve focused sections instead of loading every record. Existing records are preferred over new folders. Local maintenance does not imply a commit, push or installation in other projects.

The [context policy](docs/project-context.md) records current adoption and retention rules. Assessments belong in each project; this toolkit receives only authorized, sanitized lessons. The [rubric](skillmesh/skills/project-context/references/session-assessment.md) distinguishes observed success, gaps, unknowns and N/A. Abruptly closed chats cannot run a background closeout; recover missing context on resumption. Merely installing the plugin does not establish that a project's instructions load or that session maintenance is active.

## Outcome control with proportionate governance

[project-manage](skillmesh/skills/project-manage/SKILL.md) supplies project planning/recovery, current-position assessment, conditional schedule and AI/tool cost forecasts, and evidence-based corrective decisions. It combines delivery responsibilities while retaining real owner authority and grounded quality evidence. It does not require a PM platform, simulated management hierarchy or one artifact per activity. Context maintenance preserves authoritative control state; management expertise supplies the reasoning, without either skill invoking the other. Across several projects it keeps a [portfolio record](skillmesh/skills/project-manage/references/portfolio.md) in the portfolio's own folder, ranks the projects against the owner's time and AI budget, and links to each project's record without copying it. For work that spans sessions it keeps one record (agreed baseline, to-dos, RAIDD and review log), and its reviews use two read-only scripts to find unsaved work and to estimate owner and AI time from local session logs. To make that persistent in a project, adapt the control instruction in the existing [project map example](skillmesh/skills/project-context/assets/project-instructions.md); installation alone does not write that instruction into another project, so selection by the agent is what applies it there.

## Install and replace

For cloning on another device and editing in Codex cloud, see [GitHub and cloud setup](docs/github-and-cloud.md).

For Claude, `python scripts/build_claude_plugin.py` writes `dist/skillmesh.plugin`. Install it in Claude yourself, then check in a new session that the skill list matches [SKILLS.md](SKILLS.md); a build does not update an installed copy. The steps below are for Codex.

See [migration](docs/migration.md). Validate first, install one plugin, then archive only the superseded individual skill copies. Keep old source repositories and specialized toolkit tools available until separately migrated.

The migration helper defaults to inspection. Installation uses native marketplace registration and the Codex CLI, prepares Serena's dependencies, and preserves the previous release source for recovery. Retirement is explicit and follows verified installation. See [bundled code navigation](docs/serena.md) for setup, project activation and fallback. Unrelated plugins, global instructions and application source remain untouched.

On Windows, run [`update-skill-os.bat`](update-skill-os.bat) to pull the current branch's upstream with `--ff-only`, validate the library, rebuild `dist/skillmesh.plugin`, and rebuild/reinstall the Codex plugin using the existing installer. It requires Git on PATH, PowerShell 7, and the installer's [prerequisites](docs/serena.md). PowerShell is taken from `SKILL_OS_PWSH` when set, otherwise from PATH, its standard installation location or Codex's bundled runtime. Python is taken from `SKILL_OS_PYTHON` when set, otherwise from PATH or an existing uv Python 3.12 installation. Commit or stash tracked edits first. The script stops on failure and waits for a keypress; use `--no-pause` for automation. Claude installation remains manual. Start a new Codex task after success.

The batch file also checks the Codex CLI before updating. It uses `SKILL_OS_CODEX` when set, otherwise searches PATH and the installed Codex desktop package, then passes the resolved executable to the installer.

The updater shows a result for each step and a final summary. Detailed tool output is saved to a separate log in the Windows temporary folder for each run. If a step fails, it shows the next action, recent diagnostics and the full log path. An interrupted installation is reported as unconfirmed so you can inspect the recovery details before retrying.

## Verify and evolve

Author skills by [compiling their inputs](EVOLUTION.md#compile-inputs-into-skills): preserve semantics and safeguards while optimizing expression, structure and selective loading.

The [tooling and effort measurement roadmap](docs/tooling-roadmap.md) covers the local per-use tracking pilot, SkillMesh-bundled project-aware MCP tooling with Serena as the first candidate, deterministic offloading and SQL Server evidence access. It records accepted direction, implementation boundaries and adoption criteria; savings remain unmeasured.

The [opportunity roadmap](docs/opportunity-roadmap.md) keeps unresolved improvement hypotheses compact; implemented methods belong in their owning instructions. A roadmap entry does not authorize application changes.

Preserve detail that improves outcomes, correctness and reliable execution. Word count is a loading diagnostic, not a quality target; simplify waste without exporting errors or rework downstream. Keep reusable evaluation inputs and current evidence limits in the tree. The active toolkit starts without inherited run results, scores or installation claims. Remove disposable runs and obsolete records; preserve accepted policy and required provenance. [EVOLUTION.md](EVOLUTION.md) defines the maintenance boundary.

The plugin contains Markdown skills, manifests and a small Serena launcher/configuration. Local validation uses Python 3.10+ and PowerShell 7. Serena runs with uv-managed Python 3.12; language backends have their own prerequisites, described in [code navigation](docs/serena.md).

```powershell
python scripts/validate_library.py
python -m unittest discover -s tests -v
pwsh -File scripts/Test-Migration.ps1
```

Also run the installed skill-creator and plugin-creator validators as described in [migration](docs/migration.md). Static checks establish packaging/reference integrity, not improved reasoning. [Evals](evals/README.md) describe behavioral comparison and honest reporting of unavailable metrics.

The default library validator also uses Git to scan tracked and new non-ignored repository files for conflict markers. Passing an explicit plugin directory checks only that package, including its conflict markers, without requiring Git. Ignored local records and evaluation runs are excluded from the repository scan.

[Source reconciliation](docs/source-review.md) records what was kept, changed and not recovered. Improve observed failures, put reusable lessons in the owning skill and keep company facts in projects. [EVOLUTION.md](EVOLUTION.md) retains the high bar for added architecture.

Optimize time to a correct usable outcome. Supporting artifacts favor meaningful labels, concise facts, short action lists and genuine comparison tables; preserve the reasoning and qualifications needed to act.
