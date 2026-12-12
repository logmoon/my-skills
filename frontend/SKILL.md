---
name: frontend
description: "Build, change, or review browser UI in any stack: system consistency, information architecture, components, states, accessibility, responsive behavior, and real-browser verification. Use when implementing, fixing, or auditing a web UI."
tags: [frontend, web, ui, accessibility, browser]
---

# frontend

## When to use
You are adding, changing, or reviewing browser UI, checking that a page
works in a real browser, or auditing why a UI feels inconsistent or
repetitive. The stack can be anything: React, Vue, Svelte, Astro,
server-rendered HTML, or plain JavaScript.

This skill owns execution and consistency. If the visual direction is still
open, load `design` first. If the surface is a landing or marketing page,
load `design` and follow its landing-page reference. If the work is a diff
review rather than a build, load `code-review` and use its UI section.

## Requirements
- No required runtime for the procedure.
- `scripts/check_page.py` needs Python 3.10+ and Playwright with Chromium:
  `pip install playwright && playwright install chromium`.
- Without Playwright, use the agent's browser tool. The skill still applies,
  but the script's exact console and network evidence is unavailable.

## 1. Find the system before writing UI
Read the project, not a template:
- the package manifest and README for the stack, dev command, and build
  command;
- the token source for color, type, spacing, radius, shadow, and motion;
- the primitive components: buttons, inputs, cards, modals, tables, empty
  states, errors;
- the page shell and layout primitives;
- the test and check commands;
- two or three existing screens that do something similar.

If the project has no system, create a minimal one before adding screens:
a spacing scale, a type scale, 4 to 6 color roles, radius and shadow rules,
and a page shell. Put them in one place.

Do not introduce a second framework, component library, CSS methodology, or
state manager because it is convenient. Follow the repo.

## 2. Write a seven-line UI plan
Before markup, write:
1. shell: which existing page frame and width;
2. grid: columns, gaps, alignment, density;
3. spacing: which scale steps and where;
4. type: which roles and hierarchy;
5. components: which primitives, and which new ones are actually needed;
6. states: default, hover, focus, active, disabled, loading, empty, error,
   success;
7. facts: the facts and statuses this surface must show, one home for each,
   and what is deliberately hidden.

If a new value is not in the system, add a named token or a primitive. Do not
inline a one-off.

## 3. Build in the existing idiom
- Reuse primitives. If a variant is needed, add it to the owner component,
  not a fork.
- Use the token source for every color, spacing, radius, shadow, and motion
  value.
- Keep the page shell. A new shell is a system change, not a page detail.
- Put data fetching, state, and side effects where the project already puts
  them. Do not add a new pattern for one screen.
- Keep components small enough to read. Extract when the same markup or
  behavior appears twice, not before.
- Handle the states from the plan, including the unhappy ones.
- Write the copy as part of the component, not as filler.

## 4. One fact, one place

The page is not a report about the work. It is the work. Before adding a
component, name the fact or status it carries. If the page already says it,
change the existing element instead of adding another. A title, a lede, a
card, a notice, and a badge must not all restate the same thing.

Keep the system's working state out of the product: plans, checks, sync
status, parse counts, model names, source IDs, and "all good" notices. That
is report-mode UI. Show the result; keep the trace in logs, tests, or a
separate debug surface.

Every element should help the person decide or act. If it only reassures
them that the system did its job, remove it.

## 5. Cover the quality floor
- Keyboard: every action reachable, visible focus, no accidental traps.
- Semantics: real buttons and links, labels on inputs, alt text, headings in
  order.
- Contrast: text and UI boundaries readable in every state.
- Motion: respect reduced motion; animate transform and opacity where
  possible.
- Responsive: phone, tablet, and desktop; no horizontal scroll; no content
  hidden behind fixed bars.
- Performance: no obvious layout shift, no unbounded lists, no blocking
  image or font work on the critical path.
- Resilience: long labels, empty data, large numbers, slow network, and
  failure states.

## 6. Verify in a real browser
Run the project's check, build, and test commands. Then run the app and look
at it.

Use the skill's `scripts/check_page.py` when Playwright is available. The
skill header lists its support files. It captures a screenshot, console
errors, page errors, and failed requests. If Playwright is not available,
use your agent's browser tool in snapshot or screenshot mode. Neither one
proves a click path; script the primary flow or test it manually.

For visual changes, add `--measure`. It writes `*.flags.json` (all flags,
selectors, and paths), `*.measure.json` (full element evidence), and an
annotated screenshot next to each capture. Read the summary and flags file;
do not load the full measure file unless you need one element by ID. Confirm
each flag visually. See `references/measurement.md`.

Check at three widths:
- narrow phone, around 390px;
- tablet, around 768px;
- desktop, around 1440px.

Click the primary path. Check the empty, loading, error, and success states.
Tab through the page. Look at the screenshots, not just the code.

Details are in `references/verification.md`.

## 7. Audit consistency before calling it done
Run the audit in `references/consistency.md`:
- search for raw colors, spacing, radii, shadows, and type values outside the
  token source;
- list new components and check for duplicates;
- compare the new screen to its siblings;
- read the measurement flags for spacing, color, contrast, alignment, and
  overflow, and fix only what you can confirm;
- check the state matrix and the three widths;
- check for nested containers, gradient text, accent sprawl, decorative icons
  or badges, internal labels, duplicate nav, and unsourced metrics;
- check for repeated facts, status theater, and report-mode UI: every fact
  has one home, and no system or agent internals are on the page;
- remove one-off patterns instead of leaving them for later.

## Pitfalls
- Raw hex, arbitrary pixel values, or a new shadow because it looked right.
- A second button style, modal pattern, or empty state on one screen.
- `div` or `span` with a click handler instead of a button or link.
- Icon-only buttons without a label.
- Removing focus outlines without a replacement.
- `transition: all`, or motion that ignores reduced motion.
- Fixed heights, fixed widths, or `100vh` that break on mobile.
- Layout shift from late fonts, images, or data.
- Inconsistent labels, casing, date formats, or number formats.
- Nested containers that add a border but no grouping.
- Gradient or translucent body text.
- Decorative icons or badges that carry no meaning.
- Internal labels, IDs, or environment names leaking into the UI.
- The same fact restated in a title, lede, card, notice, and badge.
- Agent or system internals on the page: plans, checks, sync status, parse
  counts, model names, source IDs.
- A reassurance notice that exists to prove the system worked.
- A framework reactivity escape hatch used where a derived value belongs.
- Testing only the happy path at one width.

## Verify
The project's check, build, and tests pass. The page renders at three widths
without overflow. The primary path works by mouse and keyboard. The state
matrix is covered. No new raw values or duplicate primitives were introduced.
No fact is repeated across components, and no system or agent internals are
visible. A screenshot looks like the same product as its siblings.
