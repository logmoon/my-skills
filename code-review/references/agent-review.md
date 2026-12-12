# Fresh-eyes feature review

Use this after a feature is built, when the session that wrote the code is the
wrong judge of whether it is correct. For a quick diff or PR review, use the
main `code-review` process.

## Hard rule

Reviewing is reporting. Never fix what you find. Report and stop; the
developer decides what matters.

## Dispatch

Use a fresh reviewer subagent if the harness supports one. Otherwise start a
clean session or do a structured clean pass. The reviewer must not share the
builder's context.

Give it a compact brief, not the codebase:

| Field | Include |
|---|---|
| Goal and decisions | What was planned, key decisions, acceptance criteria |
| Paths | Exact changed paths and untracked files |
| Skip | Generated or unrelated files |
| Focus | 2-5 risk questions: auth, payments, migrations, permissions, data loss, concurrency, non-obvious control flow |
| Diff command | One command, e.g. `git diff -U10 HEAD -- <paths>` |
| Tests | The test command and result |

Do not paste context files, full source, or the whole diff.

## Pass

1. **Plan** - read the diff once, write a coverage ledger (file/hunk, risk,
   state), and freeze a set of specific candidates. New candidates found
   later go to DEFERRED.
2. **Investigate** - resolve each candidate to CONFIRMED, REJECTED,
   UNVERIFIED, or DEFERRED. High-risk candidates may read cross-file context;
   normal ones get one targeted read; low-risk ones are diff-only.
3. **Converge and report** - stop when no candidate is open and no new state
   is produced. A candidate still open after one targeted look becomes
   UNVERIFIED.

A candidate is a concrete way the change could be wrong: "the push handler
writes the file before verifying the hash," not "check error handling."

## Report

For a clean diff: `No issues found - [feature] is ready to ship.`

Otherwise:

```
VERDICT: SHIP | SHIP WITH FIXES | BLOCK | INCOMPLETE
COVERAGE: files/hunks covered; confirmed / rejected / unverified / deferred
FINDINGS:
- file:line - Blocker|Major|Minor - problem - evidence
UNVERIFIED / DEFERRED:
- candidate - what was not resolved, and why
```

Only CONFIRMED findings belong in FINDINGS. Do not expand empty sections.
Map Critical to Blocker, Important to Major, Minor to Minor.

## Rounds

A small, local fix verified by tests or a build/type-check does not need a
second review. Otherwise send only the new diff for one re-review. Run a full
review again only if the fix changes architecture, data flow, or another
invariant.

If the first pass returned INCOMPLETE, or the developer wants UNVERIFIED or
DEFERRED candidates resolved, resume the same reviewer with only those
candidates. That targeted pass counts as the second round. Cap at two rounds
per feature; report remaining findings and stop.

## Scope and depth

Review the diff, not the repository. Do not tour files or re-read a region.
Depth is earned by risk: a one-line auth change can be high risk; a large
generated file can be low. Do not manufacture findings to look thorough.
