# UI consistency audit

Inconsistency is usually drift, not bad taste. Each screen makes a local
decision that looks fine alone, and the product accumulates five spacings,
three button heights, and two modal patterns. This file is how to stop that.

## 1. Inventory the system
Before changing UI, write down:
- **Tokens:** the files and names for color, type, spacing, radius, shadow,
  and motion.
- **Primitives:** button, input, select, checkbox, radio, card, modal,
  drawer, toast, table, tabs, empty state, error state.
- **Shell:** page header, content width, gutters, action bar, footer.
- **Patterns:** how destructive actions look, how forms validate, how a
  success is confirmed, how a modal closes, how dates and numbers are
  formatted.
- **Breakpoints:** the widths and what changes at each.
- **Density:** compact, comfortable, or spacious.

If any of these is missing, that is the first task. Do not build a new screen
on top of an undefined system.

## 2. Audit the tokens
Find raw values outside the token source. Adapt these searches to the stack:

```sh
rg -n --glob '!**/node_modules/**' --glob '!**/dist/**' \
  '#[0-9a-fA-F]{3,8}|rgba?\(|hsla?\(' src

rg -n --glob '!**/node_modules/**' --glob '!**/dist/**' \
  '[0-9]+(px|rem|em)' src

rg -n --glob '!**/node_modules/**' --glob '!**/dist/**' \
  'border-radius|box-shadow|font-family|transition|animation' src
```

Do not treat every match as a bug. The token file will match. The question is
whether a feature file is inventing a value that already exists.

When a value is genuinely new:
- name it;
- put it in the token source;
- use it everywhere it applies;
- remove the old one-off if it is now unused.

A one-off value left in place becomes the next screen's precedent.

## 3. Inventory components
List every new component in the change. For each one, answer:
- Does an existing primitive already do this?
- Is this a variant of an existing primitive?
- Would a second screen need the same thing?

If it is a variant, add it to the owner. If it is a duplicate, replace it.
If it is genuinely new, name it, document its states, and put it with the
other primitives.

Smells:
- two button components with different heights or radii;
- two modal implementations with different close behavior;
- a page-specific card that is almost the shared card;
- a local empty state when a shared one exists;
- a second icon set or two icon sizes for the same role;
- a form field wrapper that duplicates the shared input.

## 4. Check the layout grammar
The same relationship should get the same spacing everywhere. Check:
- Does the page use the shared shell and content width?
- Do sections share one alignment axis?
- Does the vertical rhythm use the spacing scale, not per-section eyeballing?
- Do cards in a row align without fixed heights?
- Does the action bar stay reachable without covering content?
- Does the layout collapse in a predictable order?
- Does it survive long labels, empty lists, large numbers, and translation?

If a screen needs a different layout, say why. "It looked better" is not a
system reason.

## 5. Check the state matrix
For every interactive or async surface:

| State | Covered? | Evidence |
|---|---|---|
| Default | | |
| Hover | | |
| Focus | | |
| Active / pressed | | |
| Disabled | | |
| Loading | | |
| Empty | | |
| Error | | |
| Success | | |
| Permission denied | | |
| Partial | | |

The default state is the least informative. Most drift hides in the states
nobody looked at.

## 6. Check copy consistency
- One term per concept across the product.
- Buttons start with a verb and name the outcome.
- Sentence case unless the product has a deliberate convention.
- Errors say what happened, why if known, and what to do.
- Empty states say what this is, why it matters, and one action.
- Dates, numbers, currency, and names use one format.
- The same action has the same label on every screen.

## 7. Compare screenshots
Take screenshots at three widths for the new screen and one or two siblings.
Put them side by side and check:
- Do the headers sit at the same height and weight?
- Do the gutters and section gaps match?
- Do the buttons have the same height, padding, and radius?
- Do cards have the same border, shadow, and internal spacing?
- Do the empty and error states use the same layout and tone?
- Does one screen feel denser or louder without a reason?

A screenshot will catch drift that a component diff misses.

## 8. Review the UI diff
When reviewing someone else's UI change, check:
- new raw colors, spacing, radii, shadows, or type values;
- new components that duplicate existing ones;
- inconsistent button heights, icon sizes, label casing, or date formats;
- missing states;
- broken page shell or alignment;
- keyboard or focus regressions;
- responsive behavior at the narrow width;
- screenshot evidence for visual claims.

## 9. Presentation smells
Check the drift a token audit misses:
- nested containers or cards that add a border but no grouping;
- gradient or translucent text used for body copy;
- more than one accent competing for attention;
- type styles that duplicate a role, such as two sizes or weights doing the
  same job;
- decorative icons or badges that carry no meaning;
- internal names, IDs, or environment labels in the UI;
- duplicate nav links that lead to the same destination;
- metrics or trust claims with no source.

These are findings when they hurt clarity, trust, or consistency. They are
not a ban on gradients, badges, or icons used with a reason.

## 10. Report-mode UI
The interface is narrating the system's work instead of the person's task.
It repeats a fact in every component that can carry it, and it shows internal
state as reassurance.

Run a fact inventory:
1. List every fact, status, and label the screen shows.
2. Name the one place each lives.
3. If a fact appears twice, keep the one that changes a decision and remove
   the other. A second place is allowed only when it serves a different task.
4. Ask of every element: what does this help the person decide or do? If the
   answer is "prove the system worked", remove it.
5. Check for scratchpad leakage: plans, checks, sync status, parse counts,
   model names, source IDs, environment labels, review scores, or internal
   warnings shown as product UI.
6. Check for nested summaries: a page lede repeating the title, a card
   repeating its heading, an empty state repeating the body, a notice
   repeating the status card.

If the detail is only useful occasionally, put it behind a secondary link or
leave it in logs. Do not put it on the main surface.

## 11. Definition of done
- No raw values outside the token source.
- No duplicate primitives.
- The page shell and spacing rhythm match siblings.
- The state matrix is covered.
- The keyboard path works and focus is visible.
- The page works at three widths.
- The copy uses one term per concept.
- No fact is repeated across components.
- No system or agent internals are visible.
- No unexplained presentation smell remains.
- A screenshot review found no unexplained drift.

If a one-off is intentional, write down why. The next person will otherwise
copy it.
