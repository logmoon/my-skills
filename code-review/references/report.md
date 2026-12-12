# Review report format

A review is useful when the author can act on it without guessing.

## Verdict
Pick one:
- **Approve.** No blockers. Minor comments are optional.
- **Approve with comments.** Safe to merge after addressing the named
  comments, or the comments are non-blocking.
- **Request changes.** At least one blocker must be fixed first.

Do not bury the verdict at the end of a long list.

## Severity
- **Blocker:** data loss, security hole, broken build, broken core flow, or a
  change that cannot be rolled back.
- **Major:** a bug in a real path, a missing authorization check, an
  incompatible schema change, or a test that hides a failure.
- **Minor:** an edge case, a maintainability problem, a missing test that is
  not on the critical path, or a confusing error.
- **Nit:** naming, formatting, or a preference that does not change behavior.

Nits are optional. Say so.

## Finding format
```
[Blocker] src/payments/refund.py:142
The refund path writes the ledger row before the provider call. If the
provider fails, the ledger says the refund happened.
Fix: write the intent first, then the provider result, or move the ledger
write after the provider confirms. Add a test for the failure path.
```

Include:
- severity and location;
- the condition or missing guard;
- the consequence;
- a suggested direction, not a full rewrite;
- the evidence, if you reproduced it.

## Ordering
1. Blockers.
2. Major findings.
3. Minor findings.
4. Nits, clearly labeled optional.
5. What was not reviewed.
6. Residual risk.

## What not to write
- "This could be cleaner" with no specific change.
- A list of every style preference.
- A finding you did not verify, stated as fact.
- A rewrite disguised as a review.
- "Looks good" with no evidence.

## Example: approve
```
Verdict: approve with comments

[Minor] src/search/query.py:88
The new `limit` defaults to 100. The API docs say 20. Either change the
default or update the docs, so callers get one answer.

[Not reviewed] The migration on an existing production-sized table; I only
ran it on a fixture.

Residual risk: the new index adds write cost on a hot table. Worth watching
after deploy.
```

## Example: request changes
```
Verdict: request changes

[Blocker] src/auth/session.py:51
The session lookup reads the user id from the cookie and trusts it. There is
no signature check on this path, so a caller can act as any user.
Fix: verify the session token with the existing signer before the lookup.
Add a test that a tampered cookie is rejected.

[Major] tests/test_session.py:20
The test only covers a valid cookie. Add the expired, tampered, and revoked
cases.

[Not reviewed] The logout path; it was outside this diff.
```

## Review hygiene
- Cite the code, not the person.
- Explain why it matters.
- Separate blocking from optional.
- If the author disagrees, ask for the evidence, not a vote.
- If the change is too large, ask for a split instead of skimming.
