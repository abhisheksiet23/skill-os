# Visual direction: reasoned choices and the default-look check

Use this with [visual system](visual-system.md) whenever a prototype has no established look to inherit, or the change is a new direction. The visual-system table says what to decide. This file shows how decisions follow from a product, and how to tell whether yours did.

An established identity and design system win. Extend them and skip this file.

## The default look

An unconsidered prototype tends to arrive at the same place: a cream or white page, one teal or blue accent, rounded cards, pill badges, a centered column with empty sides on a wide screen, and a table with no character. Nothing is wrong with any single choice. The problem is that none of them came from this product, its users or its job.

Signs that a choice was not made:
- One accent colour used for everything that is interactive, plus status colours picked last.
- Uniform radius and the same card treatment on every surface, whatever its role.
- Pills and badges for every label, so nothing stands out.
- A content column that stops at a narrow width and leaves most of a wide screen blank.
- Type sizes and weights that differ between headings only by size.
- Icons added for decoration.

## How a direction follows from the product

Work in this order and write down each answer with its reason. Reasons are what make a direction defensible and reviewable.

1. **Who and how often.** Occasional users on a phone need legibility, one task per screen and forgiving targets. Daily users on a desktop need density, keyboard speed and quiet chrome.
2. **What the screen is for.** A decision screen shows the facts for the decision first. A browsing screen favors scanning. A record screen favors reading order.
3. **Where the weight goes.** Choose the one or two things per screen that deserve visual weight, and make everything else quieter than they are.
4. **Which facts need an unmistakable state.** Choose how success, blocked, waiting and failed differ using shape, text and position as well as colour.
5. **Then the tokens.** Type, spacing, colour, shape and motion, each with a reason tied to answers 1 to 4.

## Two worked directions

These show reasoning. They are not palettes to reuse. A different product with a different audience gets different answers, and copying these is the failure this file exists to prevent.

### A. High-volume review queue (a manager clears 150 requests a week at a desk)

| Decision | Choice | Reason |
| --- | --- | --- |
| Surface | Cool neutral grays, white rows, hairline dividers | Hours of repeated scanning; the chrome must recede so the data carries |
| Type | System UI at 13/14 px, tabular figures for dates and counts, weights 400 and 600 only | Density and column alignment; weight, not size, separates label from value |
| Accent | One deep green used only for the primary action and the current selection | The same hue never also means "success", so a green button and a green status cannot be confused |
| Status | Short text with a glyph and a tinted row edge: Ready, Blocked, Competing | Three states must read at a glance and survive greyscale |
| Shape | 4 px on controls, square table cells, no shadows | Dense grids look noisy with soft shapes |
| Spacing | 4 px base, 8 px row padding | 150 rows must scan within a few screens |
| Wide screens | Table uses the full width; a side panel shows detail for the selected row | The width is the point of a desktop tool |
| Narrow screens | Rows become two-line items; filters collapse behind one control | A phone is for a quick check, not the main job |

### B. Occasional self-service (an employee books equipment, mostly on a phone, a few times a month)

| Decision | Choice | Reason |
| --- | --- | --- |
| Surface | Pale tinted ground, dark ink, large white sheets for each step | Friendly and calm; one step per screen keeps attention on the single decision |
| Type | 16 px base, 20 and 28 px for step titles, 500 weight for labels | Legible without zoom at arm's length |
| Accent | One saturated hue for the single primary action per screen | The user should never wonder which button continues |
| Status | A full-width banner with an icon, a plain-language sentence and the next action | A conflict must say what is booked, that nothing was reserved, and what to do |
| Shape | 12 px radius on inputs and sheets, 44 px minimum targets | Touch use |
| Spacing | 8 px base, 24 px between groups | Space is cheap on one-task screens |
| Wide screens | Two columns: the form beside a live summary of what will be booked | A phone layout stretched to 1280 px wastes the screen |
| Narrow screens | The summary pins above the action button, not over it | Nothing may cover the control the user needs |

## Check the result, not the intention

Run these on the rendered output at the narrowest and widest layouts. Fix the largest failure first.

- **Squint test.** Blur the screenshot. The primary action and the main status should still stand out, and nothing else should compete with them.
- **Swap test.** Replace the product name. If the screen would suit any other product equally, the direction is generic. Name three choices that would be wrong for a different product and say why they are right here.
- **Role test.** Different surfaces (a table, a form, a banner, a toast) should differ in treatment because their jobs differ. Uniform cards mean roles were not considered.
- **Wide-screen test.** At 1280 px, is the space used for the job, or is there a narrow column in the middle of an empty page?
- **First-screen test.** At 390 px, what is on screen before any scrolling? Filters, banners or scaffolding that fill it before the content arrives are the largest cost.
- **Overlap test.** Toasts, bars, sheets and prototype controls must not cover content or controls at any width. Dock or collapse them, and test with the toast showing while the bulk bar is open.
- **Greyscale test.** Convert to greyscale. Every status must still be distinguishable.
- **Reasons recorded.** The chosen tokens and the reason for each are saved with the design artifacts, so the next change extends the direction and does not restart it.

Passing these does not prove quality. Inspect the actual rendering and compare it with products the audience already uses for the same job.
