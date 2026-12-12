# Artifact templates

Use the surface's shape, not one template for everything. These are starting
points. Cut anything the artifact does not need.

## README
```
# Name

One sentence: what this is and who it is for.

## Why
The problem it solves, in two or three sentences. No history lesson.

## Install
Exact commands, one path for the common case.

## Run
The command, the expected output, and the URL or file it produces.

## Configure
Only the settings a normal user needs. Link to the full reference.

## Verify
One command or check that proves it works.

## License / status
Only if the repo needs it.
```

Rules: a new reader should be able to run it without reading the source.
Every command is copy-pasteable. No badge wall before the explanation.

## Commit message
```
<area>: <imperative change>

Why this change exists. What was wrong or missing. Any constraint the
reviewer needs.

Tested: <command and result>
```

Subject under ~72 characters, imperative, no period. One logical change per
commit. The body explains why, not what the diff already shows.

## Pull request
```
## What
The change in two or three sentences.

## Why
The problem or the request. Link the issue if there is one.

## How
The approach and the main decision. Note the alternative you rejected if it
matters.

## Test
The commands you ran and the result. Screenshots for visual changes.

## Risk
What could break, what is not covered, and how to roll back.
```

## Email
```
Subject: <the ask or the decision>

<One sentence of context.>

<The ask, with a deadline and the next step.>

<Anything they need to decide or send.>
```

Keep it short. One ask per email. Do not bury the request in paragraph three.

## Post or announcement
```
<Concrete opening: a result, a problem, a moment.>

<The idea or the story, one point at a time.>

<What the reader can do or take away.>
```

No "In today's world." No engagement bait. One idea per piece.

## UI copy
- Button: verb + object. "Save changes." "Delete project."
- Label: the thing the person recognizes. "Notification email," not
  "webhook_endpoint."
- Helper: one sentence, only if it prevents a mistake.
- Error: what happened, why if known, what to do.
- Empty: what this is, why it matters, one action.
- Success: what changed.
- Confirmation: name the consequence. "Delete 12 files?" not "Are you sure?"

One term per concept. The button and the toast use the same verb.

## Error message
```
<What happened.>
<Why, if it is known and useful.>
<What to do next.>
```

Examples:
- "Could not save the note. The disk is full. Free space and retry."
- "That invite link has expired. Ask the owner for a new one."

Do not say "Something went wrong." Do not apologize. Do not blame the user.

## Documentation page
- Start with the task, not the architecture.
- Give the shortest working example first.
- Then the options, the edge cases, and the reference.
- Use exact commands and expected output.
- Link to the next task, not the whole manual.

## Report or memo
```
## Bottom line
The answer in two or three sentences.

## Evidence
What supports it. Numbers, sources, observations.

## What is uncertain
Gaps, conflicts, and what would change the conclusion.

## Recommendation
The next action, with an owner and a time if it matters.
```

## Changelog entry
```
## <version> - <date>
### Added
### Changed
### Fixed
### Removed
```

Only user-visible changes. Link the issue or PR when it helps.

## Review response
```
<What you changed, in order.>
<What you did not change, and why.>
<What you verified.>
```

Do not argue with every comment. Answer the blocker, note the disagreement
once, and move on.
