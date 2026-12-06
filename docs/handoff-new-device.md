# Handoff: continuing Skill OS on another computer

Paste the starter prompt into a fresh agent session opened in the skill-os repository. This guide holds no current state; the [checkpoint](toolkit-session-assessments.md) does.

## Starter prompt

> I'm continuing work on Skill OS (SkillMesh), a library of specialist agent skills. Read `AGENTS.md`, `README.md`, `EVOLUTION.md`, `docs/project-context.md`, `docs/handoff-new-device.md` and the current checkpoint in `docs/toolkit-session-assessments.md` first. Do not reload older run conclusions as current evidence. Work on `main` only (no feature branches). Run experiments, eval runs and drafts in `skill-os-test` (a sibling folder to this repo), never here. Show me planned skill wording before editing a skill. Commit or push only when I ask. Next task: <say what you want>.

## What Skill OS is

Skills are authored in `skillmesh/skills/`, one self-contained folder per skill. [SKILLS.md](../SKILLS.md) lists them. Installed copies are deployment artifacts; this repository is the authoring source.

## How skills are written

- **Compile, don't append or patch.** Recompile the whole skill into a coherent set of instructions and references. Preserve behavior, authority and safeguards, and keep detail that improves correctness. Don't cut for word count.
- **Load progressively.** A short top statement, then references read only when needed.
- **Owner design preferences.** Directional guidance over transactional rules (one line plus its reason). Light, tinted off-white default theme. Dark only on request, soft and tinted, never near-black.
- **Authorization model (accepted).** Users, Roles, Permissions, UserRoles and RolePermissions, or the equivalent existing framework relations. One role is enough when it fits. The [identity reference](../skillmesh/skills/app-backend/references/identity-and-authorization.md) owns the detail; [retained decisions](lessons-learned.md) holds the history.
- **Process economy.** Read outlines before whole files, keep sessions bounded (hand off around 120k context or 100 model calls), use cheaper models for bounded work, and add a new mechanism only if it solves a repeated observed failure.

## On the new machine

1. Clone or pull the repository. Also clone or create the sibling `skill-os-test` folder if you plan to run experiments. Test material the checkpoint names there exists only on devices that have that folder.
2. Install the package ([migration](migration.md) for Codex, [README](../README.md#install-and-replace) for Claude), then start a new session so the skill list loads.
