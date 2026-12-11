---
name: website-build
description: Implement responsive marketing websites, content, forms and integrations from an established direction, or make contained changes to an existing site. Use for production website work; skip unresolved positioning and application-dominated features.
---

# Website Build

Deliver a functioning marketing website whose implemented content, responsive composition and conversion behavior preserve the established direction.

- A successful build is one piece of evidence, not the delivered visitor outcome.

## Terms
- **Candidate:** the specific version of the site that is being built, reviewed or released.
- **Representative journey:** one entry-to-action path, including difficult content, built with the real stack and integration.
- **Risky seam:** the join most likely to invalidate the implementation, such as design into a CMS, mobile composition into real content, a form into its receiving service, or old URLs into new routing.
- **Target queries:** the searches and questions each page should answer, listed per page.
- **Crawler policy:** the owner's decision on which crawlers may access the site and for what purpose, such as search results, AI answers or AI training.
- **Real versus simulated:** a client success message, provider acceptance and downstream receipt are different facts. A mock proves only the behavior it exercised.

## Establish the implementation contract
Do this before writing code.
- Inspect the repository, the existing site and adequate content and design decisions from any author.
- Contained corrections: use the established direction. Create no new documentation tree.
- Uncertainty: resolve only what would make dependent pages speculative.
- Preserve suitable stack, provider, URLs, integrations and editing workflows.
- Authority: accounts and publicly reachable previews need the owner's authorization. Never buy or register anything, including subscriptions and domains. Ask the user to.
- Greenfield choices: read [technology selection](references/technology-selection.md).
- Routes, forms, accessibility or performance: read the relevant sections of [implementation guidance](references/implementation.md).
- New shared layouts or integrations: use the risky-seam selection in implementation guidance to prove the riskiest boundary before repetition.
- Acceptance: make it concrete around the actual entry-to-action journeys, including redesign continuity and operational destinations.

## Implement complete journeys
- Content: use real copy, purposeful composition, usable assets and mobile-first behavior.
- Journey first: implement and render a representative journey before multiplying shared layouts across pages. Include difficult content and inspect small-screen and desktop behavior so defects do not spread.
- Contained correction: inspect the affected component in its real page. Do not build a new demonstration.
- Prototype assets: reuse the good ones. Correct poor semantics, markup or accessibility.
- Truthful behavior: make navigation, validation, submission and recovery truthful. Validate at trust boundaries and integrate the real destination where available.
- Live enquiries: test them only with authorization.
- Secrets: keep them server-side. Keep private research out of public output.

## Make the source maintainable
Write source for an owner returning to code after six years.
- Logic: leave blank lines between logical blocks: input and state preparation, validation, payload construction, requests, success updates and recovery where present.
- Cohesion: keep cohesive statements together. Do not add a gap after every line.
- Expansion: expand guard, branch, catch and finally bodies, callbacks, calls and object literals. Do not pack several operations onto one line.
- Markup: in HTML, templates and JSX, make nesting, significant attributes, conditions and events visible, with gaps between meaningful sections.
- CSS: separate rules and meaningful property groups. Do not reorder cascade-sensitive declarations.
- Names: use names and boundaries that explain the visitor journey.
- Check: inspect the actual formatted source. A formatter or successful build does not establish readable spacing.
- When readability is the issue: preserve behavior and scope, and present a representative code path for owner review. It stays unresolved until the owner reviews the result.

## Prove the affected outcome
- Checks: run relevant project build and static checks and meaningful behavioral tests.
- Rendering: inspect affected pages at sizes that exercise actual breakpoints. Complete the important journeys, including failure and recovery.
- Fix and retest: correct observed defects and retest the affected behavior. Keep unrelated valid evidence. Do not rerun everything reflexively.

## Hand over so it can be challenged

**The reader is about to approve what visitors will see.** They will read in a hurry and may stop early.

- Lead with the visitor outcome, the important choices and what is not yet proven or only simulated.
- Where another reading of their words would change what visitors are told or can do, show it in a concrete case and ask.
- Follow with actual visual and functional proof and named gaps.

A hurried reader takes in about 100 words before stopping, so hold the opening to that. Shorten a warning or a decision they owe rather than move it down.

## Record and close
- Labels: use short, meaningful route and state labels. Link evidence. Do not narrate each check.
- Records: record the candidate, configuration names, important routes, the crawler-policy decision, and real versus simulated integrations in existing records.
- Publication: a preview or build does not authorize production publishing.
- Gaps: recommend added expertise only for a concrete gap, such as independent candidate quality, unresolved experience design or a genuine application boundary.

**Wording:** be truthful and growth-minded. Say "not yet" where something can still happen, and keep evidence, warnings and results exact.
