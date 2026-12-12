---
name: debugging
description: "Diagnose bugs, test failures, build errors, and performance regressions by reproducing and tracing the failure before changing code. Use when something is broken, flaky, slow, or a fix did not work."
tags: [debugging, diagnosis, testing, reliability]
---

# debugging

## When to use
A test fails, a build breaks, a service misbehaves, a page is wrong, a
performance number regressed, or a previous fix did not hold. Use it even
when the cause looks obvious. The obvious cause is often a symptom.

If the task is a code review rather than a repair, use `code-review`. If the
task is a new feature, use `backend` or `frontend`.

## Requirements
- The project's runtime and test command.
- Optional: a debugger, profiler, or access to logs. If a tool is missing,
  reproduce with the closest available evidence and state what was not
  verified.

## The rule
Do not change code until you can explain the failure with evidence. A fix
without a cause is a guess, and a guess that happens to work leaves the real
bug in place.

## Phase 1: Capture the failure
- Write the exact symptom: the command, the input, the environment, the
  output, and what should have happened instead.
- Reproduce it. If it is intermittent, measure the rate and the conditions.
- Find a command that can go red on this specific bug. A test, a script, a
  curl, a fixture, or a minimal program. If no command can fail, you do not
  have a reproducible bug yet.
- Save the full error, including the stack trace and the exit code. Do not
  paraphrase it from memory.
- Check recent changes, dependency versions, config, and environment
  differences.

## Phase 2: Minimize
Remove inputs, steps, config, and data one at a time, re-running after each
cut. Anything you can remove without losing the bug was never the cause. The
smallest reproduction becomes the regression test.

For a flaky bug, do not wait for a clean reproduction. Increase the rate:
loop the trigger, add stress, shorten timeouts, or run the suspicious path in
parallel until the failure is frequent enough to study.

## Phase 3: Locate
- Find a working example nearby. Compare it to the broken path.
- Trace the bad value backward to its source. At each component boundary,
  check what went in, what came out, and which config crossed the boundary.
- Use `git bisect` when the change set is large and the bug is deterministic.
- Read the actual code and the actual logs. Do not reason from the summary.
- For performance, measure before changing anything. A profile beats a
  guess.

Details and instrumentation patterns are in `references/instrumentation.md`.

## Phase 4: Hypotheses
Write three to five ranked, falsifiable hypotheses. Each one states a
prediction:

> If X is the cause, then removing or changing Y will make the failure
> disappear, and Z will remain unchanged.

If you cannot state a prediction, it is a hunch, not a hypothesis. Test one
at a time. New evidence reorders the list. Do not stack fixes.

## Phase 5: Fix
- Fix the root cause, not the symptom.
- Make the smallest change that addresses the cause. No drive-by refactors.
- Turn the minimized reproduction into a regression test. Watch it fail
  before the fix and pass after it.
- Run the original scenario, not only the new test.
- Run the project's full suite. Report every failure you saw, including one
  you think is unrelated.
- If the fix does not work, return to Phase 1 with the new evidence. Do not
  try fix number four on top of three failed guesses.

## Phase 6: Report
- The root cause, in one or two sentences.
- The evidence that proved it.
- The fix, and why it addresses the cause.
- The regression test.
- What you did not verify.
- The residual risk or the condition that could bring it back.

If no root cause was found, say so. Document what was ruled out. A clean
"not found" is more useful than a speculative fix.

## Stop rule
Three failed fix attempts means the diagnosis or the architecture is wrong.
Stop patching. Re-read the failure, question the assumption, and ask for a
second perspective or a design change. The fourth fix is usually the one that
adds a second bug.

## Pitfalls
- Fixing the first plausible thing without reproducing.
- Changing several things at once, so you cannot tell what worked.
- Trusting a green test that never failed.
- Treating a timeout, retry, or null check as a root cause.
- Ignoring a warning because the error is louder.
- Reading the summary instead of the stack trace or the source.
- Declaring success from a partial check.
- "It works now" without knowing why.

## Verify
You can reproduce the original failure, the regression test fails without
the fix and passes with it, the original scenario works, and the project's
suite passes. The report names the cause and the evidence, not just the
change.
