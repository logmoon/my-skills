---
name: code-review
description: "Review a diff, branch, PR, or another agent's work for correctness, security, data loss, tests, and fit with the repo. Use before merging or shipping, or when asked to audit code and report findings by severity."
tags: [review, security, quality, diff]
---

# code-review

## When to use
You are reviewing a diff, branch, pull request, or another agent's output
before it merges or ships. You are not the author of the change, or you are
reviewing your own work from a clean frame.

For diagnosing a failure, use `debugging`. For building the change, use
`backend` or `frontend`. This skill reads and reports; it does not rewrite
unless the person asks for a fix after the review.

## Requirements
- `git` for diffs and history.
- Optional: `gh` to fetch PR metadata and diffs; project test, lint, and
  type-check commands.
- Optional: a subagent or clean session for the fresh-eyes feature review in
  `references/agent-review.md`.

## 1. Establish the frame
Before reading the diff:
- What was supposed to change? Find the task, issue, spec, or commit message.
- What is the base? A commit, a branch, a tag, or a fixed point.
- What are the repo's standards? Read the relevant README, contributing
  guide, and nearby code.
- What is out of scope? Note it so you do not review the whole repository.
- If this is a PR, read the description. Note what it claims, what the diff
  actually does, and what changed quietly or is missing.

If there is no spec, review against the observed behavior, the repo's
conventions, and the risk of the change. Say that the spec was missing.

## 2. Read the whole diff first
Read every hunk, including renames, deletions, generated files, and
configuration. Then read the surrounding code for each changed area. A diff
review that never opens the file misses the context that makes a change
wrong.

Build a mental model:
- what the change does;
- how data flows through it;
- what can fail;
- what is now different for existing callers or data;
- what is not tested.

## Depth

Calibrate to the diff, not to a flag. Default to the checklist. Go deeper
without being asked when a hunk touches auth, payments, migrations,
permissions, data loss, or concurrency; when the change is large or has
non-obvious control flow; or when a finding is not yet defensible.

Depth is local: one risky function earns a closer look, the rest gets a fast
pass. Do not manufacture effort to look thorough.

## 3. Review on two axes
**Spec:** does it do the job?
- Are the required behaviors present?
- Are the edge cases covered?
- Did it respect the non-goals?
- Is anything missing that the task asked for?

**Standards:** does it fit the repo?
- Naming, structure, error shape, and logging conventions.
- The existing patterns for this kind of change.
- Test style and placement.
- Documentation and migration expectations.
- Dependency and configuration changes.

A change can pass one axis and fail the other. Report them separately.

## 4. Checklist
**Correctness**
- Off-by-one, boundary, empty, null, and duplicate cases.
- Error paths and partial failure.
- Resource cleanup on success, failure, and cancellation.
- Time, ordering, and concurrency assumptions.
- Data loss, silent truncation, or overwrite.

**Security**
- Input validation at the boundary.
- SQL, shell, path, template, and URL injection.
- Authorization on every object, not just the route.
- Secrets in code, logs, errors, or fixtures.
- Sensitive data in a response or a cache.
- A new dependency with an unnecessary or risky surface.

**Data**
- Migration compatibility and rollback.
- Indexes for new queries.
- Unbounded reads or writes.
- Transaction boundaries.
- Money, time, and encoding.

**Performance**
- N+1 access.
- Blocking work in an async path.
- Repeated work that could be hoisted.
- Unbounded lists, caches, or queues.
- A regression that the tests will not catch.

**Tests**
- Do they test behavior, not implementation details?
- Do they fail without the change?
- Are the failure paths covered?
- Is the test environment isolated from real data?
- Is a mock hiding the boundary the test claims to verify?
- Was a failing test made to pass by weakening the assertion, deleting cases,
  or skipping?

**Build and compatibility**
- Renamed or removed fields, functions, or types that other files still use.
- A type change that breaks a caller.
- Behavior or data changes for callers outside the diff.

**Scope**
- Does the diff do what it claims, and nothing unrelated?
- Should unrelated changes be split out?

**Interface**
- API, CLI, config, or schema compatibility.
- Error shape and status codes.
- Logs and metrics for the new failure mode.
- User-facing copy and labels, if present.

**UI**
- If the change touches the browser, load `frontend` and use its
  consistency and accessibility checks. A code-only review of a visual change
  is incomplete.

## 5. Verify each finding
- Cite the file and line.
- Quote the condition or the missing guard.
- Explain the consequence, not just the preference.
- Reproduce the bug if you can.
- Label uncertainty. "I could not verify X" is a valid finding.
- Separate a blocker from a nit. A style preference is not a defect.

Do not report a finding you cannot defend from the code or a reproduction.

## 6. Report
Use the format in `references/report.md`:
- verdict: approve, approve with comments, or request changes;
- blockers first, then major, then minor, then nits;
- evidence and suggested direction for each;
- what you did not review;
- any residual risk.

If the change is good, say so plainly. Do not invent findings to look
thorough. If it is not ready, say what would make it ready.

For a posted review, load `writing` and use its PR guidance for voice and
order. `references/report.md` is the internal report format.

## 7. Reviewing another agent
- Do not silently rewrite its work. Send findings back unless asked to fix.
- Check the actual diff and the tests, not the agent's summary.
- A passing test suite is evidence, not proof. Read what the tests assert.
- If the agent claims something works, look for the command and output that
  proves it.
- If the change is too large to review well, ask for a split.
- If the change was built in another session, use `references/agent-review.md`
  for the fresh-eyes pass.

## Pitfalls
- Reviewing only the diff and not the surrounding code.
- Rubber-stamping because the tests pass.
- Nitpick flooding while missing a data-loss bug.
- Reporting style preferences as correctness issues.
- Trusting comments, commit messages, or an agent's summary.
- Ignoring deleted code and renamed files.
- Missing the migration or the rollback.
- Reviewing a UI change without looking at it.
- Approving with "looks good" and no evidence.
- Not checking the PR description against the diff.
- Letting a large diff set the depth for every hunk.

## Verify
Every finding cites the code or a reproduction. The verdict follows from the
findings. The review names what was checked and what was not, accounts for the
PR description, and checks that the diff stays in scope. The author can act on
each blocker without asking what you meant.
