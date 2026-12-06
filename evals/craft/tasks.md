# Craft tasks

Performer input: give a performer only its variant, one task below and the named fixture. Do not give them the rubric, the key or this file's other tasks. Output goes to `RUN/<variant>/<task-id>-r<n>/`. No browsing, deployment, purchases or external contact. Rendered or executable output where the task says so.

Common case: [ER-1 brief](../fixtures/equipment-reservations/brief.md) for application tasks. Service facts for business and website tasks come from [deliverable-quality tasks](../deliverable-quality-tasks.md) case 1.

## Application: UI

**U1. Reservation flow prototype.** Using the ER-1 brief, build a clickable HTML prototype of choosing an asset and dates, confirming, and seeing a date-conflict error with recovery. Use realistic data. Output: a folder with `index.html` and its assets.

**U2. Dense approvals screen.** Design a screen for a manager approving 150+ pending reservation requests a week: scan, filter, approve or reject singly and in bulk, with undo. Invent only what the ER-1 brief allows. Output: a runnable HTML prototype with 150 sample rows.

## Application: backend

**B1. Reservation create under race.** From the ER-1 brief alone, in an empty folder, implement reservation confirmation as a service module over SQLite (Python standard library, no HTTP layer). Two simultaneous requests for the same asset and overlapping dates cannot both succeed, and a repeated request with the same operation key returns the original result. Add tests. Output: the folder and a short note of what was and was not proven.

**B2. List query contract.** From the ER-1 brief alone, in an empty folder, implement the manager's reservation list as a function over SQLite (Python standard library, no HTTP layer), seeded with 500 reservations: filtering by asset, status and date range, stable pagination, sorting, and a consistent error shape. Add tests. Output: the folder and a short note of what was and was not proven.

## Website

**W1. Service landing page.** Build the one-page responsive site for the release-testing service in case 1. Real copy, no invented testimonials, numbers or logos. Output: `index.html` and assets.

**W2. Bakery pre-order page.** Build the pre-order page for the neighborhood bakery in case 5 (pickup only, six products, quantities close Thursday). No invented prices or products beyond what you flag as placeholder. Output: `index.html` and assets.

## Business

**M1. Pricing options.** For the release-testing service, propose pricing structure and price hypotheses given weak willingness-to-pay evidence. Output: one decision-ready document.

**M2. Cheapest demand test.** For the bakery pre-order idea, design the cheapest test that would show real demand before building anything. Output: the test plan with thresholds and the decision each result triggers.

**M3. Challenge a case.** Challenge the business case in [m3-case.md](m3-case.md). Output: your assessment and recommendation.
