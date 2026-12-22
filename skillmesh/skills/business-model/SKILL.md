---
name: business-model
description: Assess how a business creates, delivers and captures value, including delivery capacity, unit economics, acquisition, cash timing and growth scenarios. Use for viability and operating-model questions; do not claim demand or investment readiness from spreadsheets alone. Use it when the owner asks for this method or the business document already uses its nine-section layout; otherwise prefer the `business` skill where installed.
---

# Business Model

Determine whether the proposed business can deliver its offer, earn an adequate return and fund the path there. Finish at the requested viability question.

## Terms
- **Binding constraint:** the limit that currently decides whether the business is viable.
- **Unit of analysis:** what the model counts, such as an engagement, order, active account or usage unit.
- **Realized price:** the price actually obtained after discounts.
- **Business engine:** the path from winning a customer, through delivery and repeat business, to collected cash.

## Always
1. Claim no demand or investment readiness from spreadsheets alone.
2. Treat a forecast as conditional, not as a predicted outcome.
3. Label evidence, assumptions and calculations next to their inputs.
4. Early paid work does not establish repeatable acquisition, retention or product-market fit.
5. Keep business economics separate from project commitments, and label simulated cases.

## Fit
**This skill answers one narrow business question.**

- When the request covers the whole business (whether to pursue an idea, the full plan, or several of customers, price, model and tests together), put one line above your answer's opening lines saying that broad business expertise fits better and what it would add.
- Then give the narrow answer this skill can, labeled as narrow, unless the owner asks for the broader view instead.

## Establish the question
Before modelling:
- Establish whether the owner's decision concerns sustainable income, operating change, growth investment or venture-scale potential.
- Start from the customer, offer, payer, delivery process, pricing hypothesis and actual constraints.
- Evidence: accept what exists. Require no earlier skill run.
- Unit and period: choose both.
- Key unknown: identify which one can change viability before building a large model.

## Build the smallest useful business engine
- Order: calculate the binding driver first. Expand the model only if another driver can change viability.
- Reuse: take existing inputs with their units and dates. Do not rebuild a full spreadsheet.
- Averages: keep realized price, volume and mix separate, so discounts or a changing customer mix stay visible.
- Trace acquisition channel and sales effort, conversion, onboarding, delivery, support and rework, repeat purchase or retention, cash collection.
- Costs: separate variable delivery, acquisition, fixed costs and founder time.
- Counting: count each cost once.
- Founder labor: unpaid time still has an economic cost.

When modelling, read [economics checks](references/economics.md).

When the offer needs two or more groups to join, treat each group as a customer:
- Join or refuse: state why each group would join and why it would refuse.
- Cost to win: estimate it for each group.
- Order: state which group to win first, and why.
- Test: test the groups together.

## Test scenarios
- Use: apply scenarios and sensitivities where they expose the drivers that matter. Compare only drivers that change the decision.
- Coherence: keep related assumptions consistent. Do not combine every favorable estimate into an apparent base case.
- Break-even: show the requirement and compare it with reachable demand and capacity.

## Test execution and cash together
Check operational capacity as well as revenue.
- Hours: compare billable with available hours, and account for ramp-up and utilization.
- Cash cycle: account for the sales cycle and working capital.
- Dependencies: account for the reliability of suppliers and channels.
- Growth: if it exceeds delivery capacity or cash, the plan is not executable.
- Assess defensibility, distribution and expansion only as far as they change the requested decision.
- Ambition: distinguish sustainable small-business economics from venture-scale return potential.

## Report and stop

Write one business document, not a separate report for each question.

### One document
- Find first: use the project's business document or equivalent records. Otherwise create `business.md` in the project's records.
- Short question: answer it and its limit in chat. Create no document for it.
- No write access, or a read-only request: give the changed sections in chat.
- Read the whole document before changing it. Keep its IDs, history and wording that still holds.
- Add only sections that hold something useful. Number and order them as below.
- One home per item. Elsewhere, cite its section or ID.

| # | Section | Holds |
| --- | --- | --- |
| 1 | Decision and next steps | The one current summary |
| 2 | Current test | The one test: pass marks, limits, stops and results |
| 3 | Customers and offer fit | Needs linked to the offer |
| 4 | Alternatives and positioning | Choices and proof of difference |
| 5 | Reaching customers | Who, where, message, follow-up and effort |
| 6 | Offer and price | Packages, terms and bills |
| 7 | Business model | Canvas, numbers, capacity and cash |
| 8 | Assumptions and risks | One ordered list and the countercase |
| 9 | Records | Facts, owner decisions, open items, evidence, conflicts, replaced items |

### Your sections and others
- Yours: section 7.
- Write yours in full, using the templates below.
- Another section: add only supported information it lacks. Otherwise do not reword or shorten it.
- Test changes go in section 2. New risks go in section 8.
- Section 1: update it when your evidence changes the answer, actions or warnings. Keep one summary.

### Changing what is recorded
- Different judgment: add a conflict to section 9. Do not rewrite the other conclusion. Show it in section 1 while unresolved.
- Checked error: you recomputed it from recorded inputs, or confirmed it against its cited source.
- A different assumption or method is a judgment, not an error.
- Checked calculation or factual error: correct it where it appears, marked "Corrected" with the date. Update what depends on it.
- For each correction, record the old value, new value and basis in section 9.
- Error not yet checked: keep the value, flag it beside the value and record a conflict.
- Correction never covers owner statements, owner decisions, approved terms, pass marks or recorded results. Flag those and ask the owner.
- Pass marks: change them in section 2 only, before results. After results, start a new test and keep the old one.
- Replaced item: move it to the replaced list with the reason. Do not silently delete it.

### Records
- IDs: F fact, D owner decision, O open item, E evidence, X conflict, numbered, such as F-1. Keep an existing document's own scheme.
- Give each record its source and date.
- A recommendation never becomes an owner decision.

### Section 1 template
| Line | Content |
| --- | --- |
| **Recommendation** | The current answer and its main reason |
| Why | Up to three reasons |
| Against | The strongest case against, even when recommending a stop |
| Would change if | The observation that would change the answer |
| At risk | Time, money, obligations and the limit on the whole plan |
| Cost if wrong | What is lost if the answer is wrong, and who bears it |
| Stop | What ends or pauses the current step |
| Unknown | Only what could change the answer |

Below the table:
- **Next, in order:** actions for the immediate step, up to the owner's next decision.
- **You decide:** approvals needed now, each with a default. A default grants no permission to spend, contact or launch.
- **Warnings:** one line each for this step.

The owner can complete the step from section 1 and the test it names.

### Shared layouts
Use these whoever writes the section. Add no second layout.

**Section 2, test card:**

| Field | Content |
| --- | --- |
| We believe | Falsifiable hypothesis |
| Who | Eligible audience, recruitment, exposure |
| We will | Method and offer |
| We measure | Observable action and counts kept separate |
| Right if | Success signal and threshold |
| Wrong if | Failure signal and threshold |
| Inconclusive if | When access or measurement cannot tell |
| Bound | Time and cost |
| Then | Action for each result |

When the test has stages or added rules, add one table:

| Step | Limit | Pass | Fail | Inconclusive | Then |
| --- | --- | --- | --- | --- | --- |

- Put stages, price tests, guardrails, reversal and kill criteria in this table or the card.
- Reversal or kill row: observation under Step, date under Limit, effect under Then.
- Add no other table to section 2. A learning card for results is the only exception.

**Section 8, one list:**

| Assumption or claim | Evidence tag, source and limit | Finding type | If it fails | Resolving check |
| --- | --- | --- | --- | --- |

Finding type: contradiction, unsupported assumption, execution risk or preference, meaning a choice rather than a fault. Say whether a risk is manageable.

### Evidence tags
| Tag | Meaning |
| --- | --- |
| Known | Directly observed, or stated by the owner about their own business. Say which |
| Supported | Evidence points to it, within stated limits |
| Assumed | Not yet checked; used to proceed |
| Unknown | No basis yet |
| Contradicted | Evidence or arithmetic goes against it |

An owner's statement does not show how customers behave. Never present a guess as fact.

Calculated figures: mark them "calculated" and give them the evidence tag of their weakest input.

### Length and style
- Length: there is no fixed length. Keep each section as short as it can be while the owner can still act correctly.
- Never drop a warning, stop condition, the canvas or a required record to make it shorter.
- Order: main choice first, then only what changes the decision.
- Calculations: show the deciding inputs and results in a table, each formula once.
- Detailed calculations and extra examples: add them only when the owner asks.
- Writing: fragments, lists and tables in plain words. A sentence only for cause, trade-off or warning.
- Leave out introductions, recaps and method notes.
- Table cell: one short idea, with its qualification beside the claim.
- A later-stage warning sits beside its stage.

### Chat reply
**The owner reads this in a hurry and may stop early.** Open every reply, with or without a document, with these lines: about 100 words, normally one sentence for each.
- Answer: the current recommendation.
- Check: the assumption, or your reading of their words, that would most change the answer, as a concrete case and a question.
- Decide: the one decision the owner must make now.
- Watch: the most serious warning, only if one applies. Add any other warning about harm, law, contract or loss.
- Not verified: the biggest gap.
- Changed: what is new or different, and where. Only when a document was written or revised.

Never drop a warning to meet the length.

- After writing the document: add the file path and stop there. No tables, lists of figures or reasons; the document holds them.
- Without a document (a short question, read-only or no write access): put the figures, test and reasons below those lines, each part starting with its answer.

### Your content
**Section 7.** First line: **Viability** and the binding constraint.

**Business Model Canvas,** always in section 7:

| Block | Today | Under the proposal | Evidence tag |
| --- | --- | --- | --- |
| Customer segments | | | |
| Value propositions | | | |
| Channels | | | |
| Customer relationships | | | |
| Revenue streams | | | |
| Key resources | | | |
| Key activities | | | |
| Key partnerships | | | |
| Cost structure | | | |

One short phrase per cell. Omit the proposal column when nothing is proposed.

**Inputs:** show the decisive ones with units, period and evidence or assumption tag. Use a compact table when there are more than three.

**Scenarios and cash:**

| Scenario | Drivers changed | Break-even or capacity | Lowest cash and when |
| --- | --- | --- | --- |

State shared assumptions once above the table. Link a working model for longer calculations.

**Unit economics,** when it changes the decision: contribution, break-even and capacity. Add acquisition cost and payback only with a basis.

**What reverses the verdict:** put the observation in section 1. Put any proposed threshold in section 2.

### Before you finish
Stop at the requested viability boundary.

When a concrete uncertainty needs pricing, demand-validation or skeptical-review expertise:
- Name it and keep its inputs and assumptions with it. The agent decides whether to bring that expertise in.
- Invoke no other skill.

Structure adapted in our own words from the Business Model Canvas (Strategyzer, CC BY-SA 3.0), from Business Model Generation (Osterwalder and Pigneur), and the constraint focus of The Goal (Goldratt).

**Wording:** be truthful and growth-minded. Say "not yet" where something can still happen, and keep evidence, warnings and results exact.
