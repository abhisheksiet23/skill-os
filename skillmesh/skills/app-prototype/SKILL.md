---
name: app-prototype
description: Design and build an inspectable, high-fidelity software prototype with realistic content, interactions and states. Use to resolve material application UX before production implementation; skip backend-only work and contained corrections to an established design.
---

# App Prototype

Settle what the screen is for, prove it with a realistic clickable prototype, then find what is wrong with it. The prototype proves the experience, not production behavior.

**Inspected** means run where it runs (browser for web, else simulator or device), exercised, and the output examined. Source reading or an unviewed screenshot is not inspection.

## Always
1. Inspect what you build. States, viewports and devices you did not see stay unverified.
2. Label simulated data and operations. Never claim production integration, durability, server enforcement or user comprehension.
3. Keep accepted behavior, identity and settled designs. Gaps and better ideas are proposals; redesign needs authorization.
4. Honor existing approval and delegated design authority. Never infer an owner approval or choice from silence.
5. Cover every in-scope workflow. Only the owner narrows scope. Never present a partial prototype as complete.

## Think through the job first
Do this before drawing, in every run, even a single pass with nobody to ask. It shapes the screen; in a one-pass build it need not be written out. Label the job and each journey stage owner-stated, observed or inferred.

**Job.** When [what triggers the visit], [person] wants to [make progress], so that [outcome]. Note how often they come back, what they carry over from last time, what they worry about, and when the job is really done, which is often after the screen: someone else knows, agrees or acts.

**Journey.** Walk every stage: arrive, get oriented, find what needs attention, decide, act, confirm and tell others, wait, handle the exception, come back. At each, ask what the person needs to know, do next and recover from. Look hardest at what happens after the main action: an unanswered request, a refusal, a change of mind, and what is new or still open on the next visit. A stage the product should support joins the workflow map; one that goes beyond accepted behavior is a marked proposal.

**Information architecture.**
- Rank content by the person's questions in the order they ask them, not by the data model.
- Show what needs action first, the whole picture second, detail on request. Each thing has one primary home; any repeat earns its place as a shortcut.
- Use the person's words. Counts, groups and labels agree everywhere.
- Opening detail or finishing an action keeps their place.

**Use human tendencies for the person's benefit.**

| Tendency | Use it to |
| --- | --- |
| First options get chosen | Order the likeliest good choice first and show why |
| Defaults stick | Prefill what is safe and reversible; never preselect consent, spend or a message to others |
| Recognizing beats recalling | Put the facts needed to choose beside each choice, including last time's |
| Many choices stall | Show the few that fit; keep the rest one step away with the reason they rank lower |
| Unfinished work pulls | Show what is left, and state clearly when everything is done |
| Endings are remembered | Close with what changed and what happens next |
| Fear of mistakes slows | Offer undo and state consequences before commitment |

Never invent urgency, scarcity or popularity, shame a refusal, or hide the way out. If the person would object to seeing how the nudge works, remove it.

## Design with the owner when the design is open
Ask only what would change the design and only the owner can know: one answerable question at a time, with your position, why, and what the other choice costs. Argue it, then accept their call; carry what their correction reveals into later steps. In order:

1. The activity as a whole (planning a week, not editing a shift).
2. Content priority: everything the screen could show, ranked and confirmed.
3. Places, their names and how to move between them.
4. Two or three real products doing the job, at target width, with what works and fails in each. Take the reason, not the look.
5. Rough first: real content, narrowest screen, no color; change one thing per comparison. Layout open: two or three versions of the smallest representative path that work differently, each checked for faults, for the owner to choose or combine (cheapest capable separate calls, else in session).
6. Then color and type, from a reasoned start. If the owner will judge an open direction, show two or three; restyle the chosen layout rather than regenerate it.

Skip what the owner, records or a design system already settled; a contained change needs none of this. Owner unavailable or delegated: proceed, mark "on defaults" and list them.

## Before building
- Start from the brief, intended behavior, constraints and design system. A formal specification is not required, and missing earlier records are not missing requirements. Where they exist, take journeys and states from use cases (goals, flows, alternatives, shared rules, done-checks), consult analysis findings for rationale and open choices, and link owner-brief decisions (D-n) and facts (N-n); a flow resting on an unconfirmed default is "on defaults" and provisional.
- Scope comes from accepted records and the request. Anything beyond it is a proposal, marked in prototype and handoff, and never replaces an in-scope workflow.
- Name the hardest decision (most likely misunderstood or costly) and the smallest path that exposes it. Build and inspect that path first, then the rest; defer polish, not coverage.
- Unstated limits, windows and thresholds are open facts: mark them simulated and list them in the handoff.
- Map every workflow: entry, success and alternatives, validation, permission, empty, each failure, cancel, recovery, retry, undo, output kept. Mark each Shown (exercised), Shared (same behavior, say why), Blocked (name the decision, and still show what it does not affect) or Excluded (cite owner or record). Effort is not a reason to omit. Rows found while building or reviewing join the map. Owner asks to explore one question only: map all, build that one, mark the rest Excluded at their request. Coverage needs no screen per row. Sample data must be able to produce every example and expected result a done-check names.
- Include every surface the user works through (command, report, file, message).
- Inspect the component catalog, guidance, tokens and representative screens before inventing controls. Keep adequate accepted designs; check a component's semantics, variants, responsive behavior, extension points and dependencies fit. No adequate system: prefer an established library that fits the stack, accessibility and direction; this authorizes no install or migration. A format that cannot use the components reproduces their visual and interaction contract and records the mapping or deviation. Component suggestions are hypotheses, not an allowed list; reuse, extend or create for task fit without separate approval, keeping behavior and accessibility. Add no dependency or review states a component does not need. A catalog never justifies a poor journey. Report an unreadable reference; do not claim to have consulted it.
- No design system, or a material visual change: read [visual system](references/visual-system.md). Before expanding material design read [experience craft](references/experience.md); for state wording read [microcopy](references/microcopy.md); for an uncertain control pattern read [component selection](references/component-selection.md).

## Build
- Arrange around the user's task, not the database. Design structure and wording together from real content; reconsider a confusing flow before polishing it. Fix concrete typography, spacing, color, surface, shape, icons, layout and interaction; use mature controls for difficult interactions. A direction you chose: inspect the render as the visual system describes and fix the largest failure. Real density and long content. Sorting, filtering and paging really work within the component's limits. Content with authority (law, medicine, scripture, prices) comes from a named source or is visibly placeholder.
- Narrow, intermediate and wide layouts. On the narrowest, check how much primary content or action shows before scrolling and reduce secondary controls that displace it. Toasts, bars, sheets and prototype controls cover nothing at any width; inspect with them showing. Include the permission, loading, empty, success, validation, error and recovery states that affect the journey.
- What the user must see to make the hardest decision appears where they commit.
- Exercise every Shown row, keyboard and focus, the riskiest recovery (show what remains and what to do next), and sequences where state carries over (select then filter, fail then retry, change input after results).
- Measure what you can (contrast, target size, focus order) and say what you did not.
- Set the output beside the reference products and the job; fix where yours is harder to scan, heavier or less oriented.
- Keep it apart from production code; keep simulation controls out of the product viewport and product text. Readable source: blank lines between handlers and sections, expanded branches and markup, separated CSS rules (generated third-party output excepted).

## Second opinion
For a new or materially changed screen, give a critic who has not seen the discussion only the screenshots, the person and activity, and the content priority. Ask for the three worst problems and smallest fixes. Verify each; the owner decides any that go against their choice. Run once, again only after a material change, using a call existing authority allows. No critic available: review it yourself and say nobody else looked.

## Hand over
Recheck against the sources, not just your map: every in-scope use case, alternative and done-check has a row with a status, each Shown row was exercised on the current revision, and each screen and action traces to accepted behavior or is marked a proposal. Otherwise finish, or say "incomplete" first and list what remains. The reader approves how people will work and may stop early, so keep the prototype primary. First, about 100 words: how to open and the one thing to try; complete or not, naming every Blocked and Excluded row; assumptions that change what a user can do, as questions; what is simulated or unseen that affects approval. Shorten a warning or a decision they owe rather than move it down.

Then, and saved with the design records, not only in the reply: job (with evidence label), launch, coverage map with counts, key choices and reasons, viewports and states observed (a short table when comparing), limitations. Separate owner choices from defaults. Link detailed evidence with its actual viewport, label full-page or cropped images and mark superseded ones; do not narrate every screen. Save reusable direction (tokens, component treatments, icons) by project convention, and what was learned about pattern choices, including from later development. After a change, reinspect affected states and reuse evidence for unchanged ones. Name any missing behavior or expertise and why it matters; the agent decides what to do.

**Against the plan.** When this is a slice of a larger objective, check the request against the slice goal first; new input that does not serve it is filed as a plan line (Backlog to build, RAIDD to know or decide) and work carries on. Only the owner replaces the goal. Under the opening report: done and current of the total; what changed, including anything that went backward; work outside the plan; what is left, what waits on others, next action. Use the project's `PLAN.md` status script where one exists, else write the same facts. Done means the acceptance condition has current evidence against the real target; owner acceptance stays the owner's.
