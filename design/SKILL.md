---
name: design
description: "Choose and critique visual direction for any surface: hierarchy, type, color, layout, motion, and copy. Use when a screen, game UI, deck, or document should look intentional, or feels generic."
tags: [design, ui, ux, visual, critique]
---

# design

## When to use
The visual direction is open, a screen feels generic, or someone asks why
an interface looks off. This skill owns the decision layer: what the surface
should feel like, how it is organized, and what it says. Implementation
belongs to `frontend`; a code diff belongs to `code-review`.

Do not use it to justify a favorite aesthetic. The brief, the existing design
system, and the audience decide. If the brief names a reference, palette, or
font, follow it exactly. For the prose itself, `writing` owns the rules; this
skill decides what the interface needs to say and where it sits.

## Requirements
- No runtime dependencies.
- A browser or screenshot tool is useful for the post-build critique. Without
  one, inspect the rendered output in the agent's preview and say what was not
  seen at other widths.

## Decide before you decorate
1. Name the audience and the one job of the surface. If you cannot state the
   job in one sentence, the surface is not ready to design.
2. Read the existing system: tokens, type scale, components, page shell,
   spacing rhythm, motion timings, copy patterns. A new surface joins the
   system; it does not start a second one.
3. If there is no system, propose a small one: 4 to 6 named color roles, one
   or two type families with a scale, a spacing scale, radius and shadow
   rules, and a page shell.
4. Write a compact plan before any markup:
   - color roles, as named values;
   - type roles and the scale;
   - layout concept, in prose plus a rough ASCII wireframe;
   - hierarchy and alignment;
   - motion, only if it communicates something;
   - copy voice and the words that carry the interface.
5. Read the plan back against the brief. If a choice would be the same for
   any similar project, it is a default, not a decision. Change it or say why
   it is right here.

## One memorable thing
Spend boldness in one place. Let one element carry the identity and keep the
rest quiet and disciplined. A page where every section competes has no
hierarchy.

Structure is information. Borders, numbering, dividers, labels, and eyebrows
should encode something true about the content. Numbered markers only when
the content is actually a sequence. A label that exists to decorate is noise.

## Generic defaults to check
These are legitimate for some briefs, but they are defaults rather than
choices. If the plan uses one, make sure the brief asked for it:
- warm cream, high-contrast serif, terracotta accent;
- near-black with one acid-green or vermilion accent;
- the SaaS card kit: identical rounded cards, one radius, one soft shadow,
  gradient washes used as decoration;
- all-caps eyebrows above every heading;
- middle-dot metadata strings and `WORD — fragment` labels;
- monospace for small data labels;
- an arrow appended to every link or button;
- fade-and-slide-up on every section, hover motion on every card.

## Flow and layout
A visual plan without a flow is a poster. If the surface is a landing or
marketing page, load `references/landing-page.md` for the offer, proof, and
trust checks. If the surface has interaction, load `references/flow.md` and
answer:
- What is the entry point, the primary action, the exit, and the back path?
- What happens on failure, and how does the person recover?
- What are the empty, loading, error, success, disabled, and permission
  states?
- Is there exactly one primary action, with secondary actions quiet and
  destructive actions separated?
- Does the layout use one shell, one grid, one alignment axis, and a spacing
  rhythm that repeats?

## Build, then critique
When implementation starts, load `frontend` and follow its system pass. After
the first build:
1. Look at a screenshot at phone, tablet, and desktop widths.
2. Remove one accessory. If nothing is lost, remove another.
3. Check hierarchy: can someone find the primary action in one glance?
4. Check contrast, focus, and reduced motion.
5. Compare the screen to its siblings. A new pattern needs a reason.
6. Fix what the critique found, then stop. Do not keep polishing past the
   point where the brief is satisfied.

## Pitfalls
- Designing a mood instead of a surface with a job.
- Copying a trendy default and calling it a concept.
- Using type, color, or motion as decoration with no informational role.
- Letting every section have equal weight.
- Treating a screenshot as proof without checking keyboard, focus, or states.
- Inventing copy that makes the design look good but says nothing true.
- Adding a second design system because the first one was not read.

## Verify
The surface has a named audience, one job, a committed visual direction, a
layout that follows the existing shell, and copy that says what it means. A
screenshot at three widths looks like the same product, not three unrelated
pages. If the direction was open, the plan explains why it is not the generic
default.
