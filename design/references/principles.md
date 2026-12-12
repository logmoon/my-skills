# Visual principles

Use this after the brief and the existing system are understood. These are
working rules, not a style. When the brief disagrees, the brief wins.

## Start from the subject
The subject's world supplies the visual vocabulary: its materials, tools,
language, history, and audience. A dashboard for analysts and a game menu for
a 9-year-old should not share a palette, typeface, density, or tone.

If the brief does not name the audience or the job, propose one concrete
reading and confirm it. A design for everyone is a design for no one.

## Hierarchy
Every surface answers three questions in order:
1. What is this?
2. What matters most here?
3. What do I do next?

Use size, weight, color, and position to answer those questions. Do not use
all four at once on every element. One strong signal beats five weak ones.

A page with three competing primary actions has no primary action. Make the
intended next step obvious and let the rest recede.

## Typography
- Use one family, or two with clearly different jobs. More than two usually
  reads as indecision.
- Set a scale with intentional steps. Do not pick sizes one element at a
  time.
- Count the styles on the page. If two sizes or weights do the same job,
  merge them.
- Body text usually wants a line length under 80 characters. Serif text can
  take slightly more; give it slightly more line height.
- Use weight and spacing for emphasis before adding another color or size.
- Headline type can be a visual element, but it still has to be readable.
- Avoid the generated-page tells: one word in a different color or italic,
  all-caps labels on everything, a tracked-out eyebrow above every heading.
- Check the actual text, not lorem ipsum. Real content exposes bad measure,
  bad wrapping, and bad hierarchy.

## Color
- Start with roles, not a mood board: background, surface, text, muted text,
  border, primary action, destructive action, success, warning. Four to six
  named values are usually enough for a small surface.
- Check contrast against the real backgrounds, including hover and disabled
  states. Body text needs to remain readable; large text and UI boundaries
  have their own thresholds.
- Do not use color alone to carry meaning. Pair it with text, an icon, a
  pattern, or position.
- Pick one accent for action and attention. The other colors carry meaning
  (success, warning, destructive), not decoration.
- Set body text in a solid color. Gradient or translucent text is a
  legibility risk; reserve it for a deliberate display moment.
- A dark theme is a second set of roles, not an inverted filter. Check
  shadows, images, charts, and semantic colors separately.
- Gradients, glows, and tinted near-blacks are choices. Use them when they
  serve the brief, not because a component library shipped them.

## Layout
- Choose a page shell: header, content width, gutters, and section rhythm.
  Every page in the product uses the same shell unless there is a reason.
- Choose a grid and an alignment axis. Left-aligned content that shares one
  axis reads as calm; centered and left-aligned sections mixed on one page
  read as drift.
- Use a spacing scale. The same relationship gets the same gap everywhere.
  Do not tune each margin by eye in isolation.
- Density is a decision. A data tool can be compact; a landing page can
  breathe. Pick one and keep it.
- Group by proximity before adding a border or a card. A card is not the only
  way to show that things belong together.
- Remove a container or card when proximity, alignment, or a heading already
  groups the content. A nested box adds weight without meaning.
- Design the narrow width first if the surface will be used on a phone. Then
  let it gain columns, not lose them.
- Test with long labels, empty lists, large numbers, and translated strings.
  Layouts that only survive the happy path are not finished.

## Images and icons
- Crop, tone, and place an image so it belongs to the composition. A stock
  photo on a plain background reads as pasted on.
- Use an icon for recognition or action. An icon that only decorates is
  noise; cut it.
- Keep one icon family and a small set of sizes. Decorative icons should not
  compete with labels.

## Motion
- Motion should explain a change: where something came from, what it belongs
  to, or what just happened. If it only decorates, remove it.
- One orchestrated moment usually beats scattered hover and entrance effects.
- Prefer transform and opacity. Avoid animating layout properties.
- Respect reduced motion. Replace large movement with a stable end state or
  a short fade, not a faster version of the same movement.
- Make motion interruptible. A person who acts again should not wait for an
  animation to finish.

## Copy as design material
Words are part of the interface, not decoration added after layout.
- Name things by what the person recognizes, not by how the system is built.
- Use the same term for the same concept everywhere. A button that says
  "Publish" produces a message that says "Published," not "Saved."
- Buttons say what happens: "Save changes," not "Submit."
- Errors say what happened, why if known, and what to do next. They do not
  apologize and they are not vague.
- Empty states say what this is, why it matters, and one action.
- Hide internal names, IDs, environment labels, and implementation terms
  unless the person needs them to act.
- Specific beats clever. Name the thing, the person, and the result. For the
  prose rules, see `writing`.
- Cut any sentence that only makes the page sound impressive.

## Self-critique
Before calling the direction settled:
1. Look at it at phone, tablet, and desktop widths.
2. Squint. Does the hierarchy survive?
3. Remove one accessory. Then remove one more if nothing is lost.
4. Check the generic defaults list in `SKILL.md`. If the design uses one,
   make sure it was chosen.
5. Compare it to the last screen you made. Does it belong to the same
   product?
6. Check the states, not just the default. The default is the least
   informative view of a UI.

## A short worksheet
Write this before code or handoff:

```
Audience:
Job of this surface:
One memorable thing:
Color roles:
Type roles and scale:
Shell, grid, alignment:
Spacing rhythm:
Motion:
Copy voice:
States:
What I removed:
Why this is not the generic default:
```
