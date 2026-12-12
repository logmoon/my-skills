# PR descriptions and review write-ups

## Voice

Casual-professional, not corporate. Say what is true plainly. Cut hedging
filler ("it seems like," "might possibly"), jargon, and gushing. A genuine
"good work" is normal; a praise section is not.

Never mention the agent, model, tooling, or the review/writing process. No
"I checked," no "this review," no tool names. It reads like a person wrote it
about the code.

## PR description

Title: conventional-commit prefix (`feat:`, `fix:`, `perf:`, `tests:`),
specific enough to stand alone.

Default structure:

1. **Problem** - what is actually wrong or missing, in plain terms.
2. **What this does** - by file or module, specific bullets, not a paragraph.
3. **Verification** - what was actually run or checked.
4. **Reviewer notes** - what to watch, manual steps, anything left out.

Bug fixes add **Root cause**. A deploy or rollout step adds **Deployment**
with the exact command.

Small changes skip the scaffold: a couple of plain sentences plus a short
`Changes:` list. Say why the approach was chosen and what was deliberately
left out, not just what moved. Skip a section if there is nothing to say in
it.

## Review write-up

- Open with a short human read: "Good work on the PR," "Clean fix," "Tested it
  and it works." If there is one finding, lead with it. The disposition comes
  at the end.
- Group findings by severity: Blocker, Major, Minor, Nit. Number them within
  each group. Name the file and line, explain why it matters, and give a
  concrete fix where one exists.
- First person is normal: "I'd suggest," "worth considering." Specific
  opinions, no hedging.
- Findings only. Do not restate the PR description, summarize the diff, or
  narrate the review. Structural or process problems come before line items.
- State what was actually verified in one or two lines. If nothing was run,
  say that.
- Close with the disposition: approved, approved once X is fixed, or needs
  another pass. A one-liner is a complete review for a clean PR.

For an internal review report, the `code-review` skill's `references/report.md`
is verdict-first. This file is for posted reviews and PR descriptions.

Example register:

> **1. Membership is read before the transaction** - `file.ts:120`. Two
> simultaneous leaves both promote. Fix: re-read members inside the
> transaction.
>
> Not: "There appears to be a potential concurrency concern that may warrant
> attention."
