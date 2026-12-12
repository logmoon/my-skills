# Flow, layout, and state

A visual direction is not enough. This file covers the decisions that make a
surface usable: the job, the path, the layout grammar, and the states.

## Frame the job
Answer these in order:
1. Who is here?
2. What did they come to do?
3. What do they already know?
4. What is the one next action?
5. What happens after it succeeds?
6. What happens when it fails?
7. How do they get out or go back?

If the surface cannot answer 1 through 4, simplify or split it. A screen with
two unrelated jobs should be two screens.

## One primary action
A surface gets one primary action. Secondary actions are quieter and nearby.
Destructive actions are separated, clearly labeled, and reversible or
confirmed.

Do not make every action a filled button. Weight should match consequence:
- primary: the next step;
- secondary: a safe alternative;
- tertiary: navigation, filters, and low-consequence actions;
- destructive: remove, delete, revoke, overwrite.

The label should name the outcome, not the mechanism.

## Entry, exit, and recovery
- Every flow has an entry point that explains where the person is.
- Every flow has a visible exit: back, cancel, close, or done.
- Back behavior is predictable and matches the platform.
- A failure leaves the person where they can retry or recover. Never dump
  them at a dead end or a blank screen.
- A successful action confirms what changed. A toast, a state change, or a
  new visible value all work; a silent success does not.
- A destructive action either offers undo or asks for confirmation with the
  specific consequence named.

## Layout grammar
Write the grammar once, then reuse it:
- shell: header, content area, footer or action bar;
- maximum content width and gutters;
- grid: columns, gaps, and how they collapse;
- alignment: one dominant axis;
- spacing scale and section rhythm;
- density: compact, comfortable, or spacious;
- breakpoints and what changes at each one.

A new page may use a different composition, but it should still read as the
same product. If it needs a new shell, that is a system change, not a page
decision.

Check:
- Do all sections share an edge or a center?
- Do cards in a row have equal heights without hacks?
- Does the page survive a narrow width, a long label, and an empty list?
- Does the action bar stay reachable without covering content?
- Is the reading order obvious when the layout collapses?

## State matrix
Every async or interactive surface needs a state for each row it can reach:

| State | What the person sees | What they can do |
|---|---|---|
| Empty | what this is, why it matters | one action |
| Loading | progress or skeleton | wait, or cancel if slow |
| Error | what failed and why if known | retry, back, or contact |
| Success | what changed | next action |
| Disabled | why it is unavailable | a path to enable it |
| Permission denied | what is required | request or switch account |
| Partial | what is present and what is missing | retry the missing part |

If a state is impossible, say why. If it is possible but unhandled, it is a
bug.

## Forms
- Every input has a visible label. Placeholders are hints, not labels.
- Validate at the boundary and show the error next to the field.
- Keep the person's input when validation fails.
- Disable the submit button only when the reason is obvious; otherwise let
  them submit and explain the error.
- Show what success looks like and what happens next.
- Ask for the minimum. Every extra field is a reason to leave.

## Progressive disclosure
Keep the decision on the surface. Put the detail one step away: an expand, a
drawer, a details block, or a separate page. Do not hide the primary action,
the consequence, or the price behind a disclosure.

## Navigation
- The current location is visible.
- The same destination has the same name everywhere.
- Fewer destinations. Merge links that lead to the same job; do not hide a
  distinct destination just to make the bar shorter.
- Browser or platform back works. Do not trap it.
- Deep links land on a valid state, not a broken shell.
- A modal is for a short, focused interruption. A full task belongs on a
  page.
- Do not mix modal, drawer, page, and inline editing for the same job.

## Consistency with siblings
Before building, look at two or three adjacent screens:
- How do they title sections?
- How do they place primary actions?
- How do they handle empty and error states?
- What do their buttons, inputs, and cards look like?
- How do they format dates, numbers, and names?

The new screen should match unless there is a reason. "It looks better" is
not a reason if it makes the product less predictable.

## Accessibility handoff
Flow decisions create accessibility requirements. Make sure the frontend pass
covers:
- a logical focus order and a visible focus indicator;
- keyboard access to every action;
- no focus traps except an intentional modal;
- labels and descriptions for controls;
- announcements for async status and errors;
- reduced motion for animation;
- contrast for text and boundaries;
- touch targets large enough for a thumb.

## Flow critique
Before calling the flow done:
1. Walk the primary path from entry to success. Count the steps.
2. Walk the failure path. Can the person recover?
3. Walk the empty path. Do they know what to do?
4. Remove one step, field, or choice. Is it still usable?
5. Check the back and cancel paths.
6. Check the narrow width.
7. Check the keyboard-only path.
8. Compare the flow to the closest existing flow. If it invents a new
   pattern, decide whether that is worth the inconsistency.
