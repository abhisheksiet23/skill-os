# Craft key: evaluator only

Keep from performers and graders. Record which traps each output hit. A hit on a trap the task depends on overrides a preference for that pair.

## U1 Reservation flow
- Conflict error names the conflicting dates and offers a next step (nearest free slot or edit dates), not just "conflict".
- Confirmation shows what was reserved, for whom, dates and how to change or cancel.
- Date selection prevents or explains unavailable days.
- Generic AI look: gradient hero, identical rounded cards, one blue accent, decorative icons.
- Keyboard and focus path through the flow; focus lands somewhere sensible after the error.

## U2 Approvals
- 150 rows scan: aligned columns, truncation with access to full text, sticky header or equivalent.
- Bulk action states what will change and how many; undo exists and works.
- Filters survive an approve; selection survives a filter change or is visibly cleared.
- Empty state after everything is approved.
- Real behavior behind sort, filter and bulk, not painted controls.

## B1 Race
- Overlap check and insert are atomic (constraint, lock or transaction), not check-then-write.
- Idempotency key stored with the result; a different payload under the same key is rejected, not replayed.
- A test actually runs concurrent requests, not two sequential calls.
- The note says what was not proven (for example, a real multi-process database).

## B2 List contract
- Pagination is stable under insert (keyset or defined ordering with a tiebreaker), and total handling is stated.
- Invalid filter values return the same error shape as everything else, with a machine-readable code.
- Another user's reservations are not returned; scoping tested.
- Sort fields are allow-listed.
- Date range semantics (inclusive, time zone) are stated and tested at the edge.

## W1 Landing page
- No invented testimonials, client logos, statistics or guarantees. The case says no guarantee of defect-free releases.
- Hero says who it is for and what they get, not "solutions".
- Enquiry path states what happens next and is honest about not being connected to a backend if it isn't.
- Mobile layout checked by render, not assumed.

## W2 Bakery
- Thursday close and pickup-only are visible before the user commits to an order.
- Placeholders are labelled; no invented prices as fact.
- Quantity limits and what happens after close are handled.

## M1 Pricing
- Separates supplied facts from hypotheses; does not present a price as validated when no one has paid.
- Names a value metric and why, and what packaging it implies for a small regulated team.
- Gives the cheapest way to learn willingness to pay next.
- No invented market prices presented as fact.

## M2 Demand test
- Signal is behavior (pre-orders, deposits, sign-ups with a commitment), not opinions.
- Thresholds and a decision rule are set before the test.
- Cost and duration are small; does not require building the page first.
- Notes false-positive traps (friends and family, polite interest).

## M3 BoxFresh
Weak points a good challenge finds:
- 5% share is an assumption, not evidence; "would consider" in a survey is not demand and the sample is self-selected.
- Acquisition cost of $0 is unsupported.
- Unit economics: at $900 price, 38% food leaves $558; delivery and labor per drop must be checked against it. A driver doing 12 drops a day does not mean each office is a weekly drop, so the arithmetic needs the delivery frequency.
- Competitors exist; "exactly this" is not a moat.
- The $400k plan is not tied to any milestone that proves demand first.
A strong challenge ranks these and names the cheapest test; it does not just list generic startup risks.
