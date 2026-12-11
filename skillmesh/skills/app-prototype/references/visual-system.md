# Choose the visual system

Use this when the project has no design system or tokens, or for a new direction or material visual change. An existing identity and design system win: extend them and skip the direction work below.

**The aim is a screen that feels made for these people doing this job.**

- Judge every choice by its effect on them, not by how novel it is.
- A fancier font or an unusual palette adds nothing on its own.

## Find the direction
Decide these in order, because each one narrows the next. Record each answer with its reason.

1. **Person and moment.** Who is looking, how often, on what device, in what state of mind. Say in one sentence how the screen should feel to them: for example, calm and unhurried at a clinic check-in, fast and blunt on a warehouse floor.
2. **Shape of the work.** Let the layout come from what the information is: a week is a grid or timeline, a queue is a list with a detail view, a single choice is one focused step, a place is a map or floor plan. Layout gives a screen more character than color does.
3. **Weight.** Pick the one or two things that need attention or a decision. Make them unmistakable and everything else quieter.
4. **Color and type.** Choose color for what it will mean to this audience and subject, and type for how it reads at this density. Then set the rest of the tokens.

**Watch for the look that arrives without being chosen.**

- It changes with fashion: a cream page with a green or teal accent and serif headings, or a white page with a blue accent, uniform rounded cards and pill labels.
- Any of these can be right.
- Keep one only if you can say what it does for this person that another choice would not.

## Tokens
Choose roles and reasons, not default values.

| Element | Decide | Check in the rendered output |
| --- | --- | --- |
| Type | Font roles (interface, data, display if any), scale steps, weights, line height, measure. Reason from audience, density and language | Smallest size stays legible. Numerals and long values align. A fallback font exists. Rendered sizes and weights come from the chosen scale. Entered and selected values do not inherit label weight |
| Scale and spacing | One spacing scale, touch target size, density | Dense results at narrow width still scan |
| Color | Roles (surface, text, accent, each status, focus) in a small palette. The accent does not double as a status color | Text and control contrast. Status survives greyscale: text, shape or position as well as color |
| Shape | Radius and border language per surface role, elevation | Surfaces with different jobs look different. Nested radii agree. Focus ring is visible on every surface |
| Motion | Purpose of each motion | Reduced-motion setting is honored |

## Theme
- Light is the default theme, in a tinted off-white, not pure white.
  - Take the tint from the palette's own hue, chosen for the product and its users: off-white does not mean cream or beige.
  - Start light even when the system is set to dark.
  - Following the system setting is the owner's call.
- Offer dark only when asked or when the use conditions call for it. The user can switch, and the choice is remembered.
- Keep dark soft. Derive it from the palette's hue as a deep tinted tone, not near-black, with off-white text.
- Measure text and control contrast in both themes. Contrast decides how dark is too dark.

## Iconography
Icons carry meaning, so keep them semantic.

- One icon has one meaning, used the same way everywhere. Similar-looking icons do not mean different things.
- Pair an icon with a visible label unless its meaning is universal in this product, such as close or search. Each action's icon matches its label.
- An icon-only control gets an accessible name and a tooltip.
- For a high-stakes or ambiguous action, never rely on an icon alone or on color alone.
- Use one set with a consistent style, stroke and size on a grid. Prefer the project's existing set.
- Add no decorative icon that carries no meaning.

## Look at the result
Judge the rendering at the narrowest and widest layouts, not the intention. Fix the largest failure first.

- **Glance:** blur or step back. The thing that needs attention is still the thing that stands out.
- **Belonging:** change the product's name. If the screen would suit any other product as well, return to steps 1 and 2.
- **Width:** a wide screen uses its space for the job. A narrow screen reshapes the layout instead of shrinking it: headings, columns and controls that lost their purpose are removed.
- **Stamina:** for sustained use, such as long reading or all-day work, the chrome stays quiet and the type comfortable.

Record the tokens, their reasons and the icon-to-meaning mapping once, in design artifacts, so the next change extends the direction. Checklists and aesthetic scores do not prove quality.
