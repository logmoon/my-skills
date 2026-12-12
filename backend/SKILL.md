---
name: backend
description: "Build or change servers, APIs, CLIs, databases, and background jobs in any language. Use when designing server-side behavior, data, migrations, concurrency, errors, security, or tests."
tags: [backend, api, database, cli, jobs]
---

# backend

## When to use
You are designing or changing server-side behavior: an HTTP or RPC API, a
CLI, a database schema, a background worker, a queue consumer, or a service
that another system calls.

This skill is stack-agnostic. Detect the language and framework from the
repo, then follow its conventions. If the change is only UI, use `frontend`.
If something is broken, use `debugging` first.

## Requirements
- The project's runtime, package manager, and database or migration tools.
- A way to run the app and its tests locally. If a service is unavailable, use
  a container or a stub, and say what was not exercised.

## 1. Read the existing shape
- package manifest, README, and run/test commands;
- existing routes, handlers, commands, or workers;
- the data layer and migration convention;
- the error shape and status codes;
- the auth and permission model;
- the logging and observability convention;
- two or three similar features.

Do not introduce a new framework, ORM, queue, or folder structure because it
is convenient. The smallest change that fits is usually the right one.

## 2. Define the contract before code
Write down:
- inputs, types, ranges, and required fields;
- outputs, including the shape of an empty result;
- error shape and which failures are client vs server;
- authentication and authorization, object by object;
- idempotency, retries, and duplicate handling;
- pagination, filters, and limits;
- ordering and consistency expectations;
- timeouts and cancellation;
- what happens on partial failure.

If the contract is unclear, the implementation will invent one. Make the
decision explicit, then build.

## 3. Data
- Model the data around the questions it must answer, not around the current
  screen.
- Add constraints and indexes in the same change as the query that needs
  them.
- Every schema change gets a migration that can be applied to existing data.
- A destructive migration needs a backup, a verification step, and a rollback
  plan.
- Do not use floating point for money. Do not store local times without a
  zone.
- Avoid unbounded queries, unbounded lists, and N+1 access. Add a limit even
  when the data is small today.
- Keep one writer per record or use the database's concurrency control. If
  you cannot explain the conflict behavior, do not ship the write.

Details are in `references/data.md`.

## 4. Concurrency and failure
- Every external call has a timeout.
- Long work is cancellable or resumable.
- Retries have a bound and a backoff. Do not retry a non-idempotent write
  without an idempotency key.
- A partial failure leaves the system in a state someone can inspect and
  repair.
- Do not block the event loop or the request thread with disk, network, or
  CPU-heavy work.
- Queues have a bound. A full queue is a decision, not a silent drop.
- Clean up files, locks, connections, and subprocesses on every path,
  including cancellation.

## 5. Security
- Validate at the trust boundary. Do not trust a client because it is
  internal.
- Use parameterized queries. Never build SQL from strings.
- Do not pass user input through a shell. Use argument arrays.
- Check authorization for every object, not just for the route.
- Resolve file paths and reject traversal.
- Treat outbound URLs as untrusted. Guard against SSRF.
- Keep secrets in the environment, a keyring, or a secret store. Never in
  code, logs, error messages, or test fixtures.
- Redact tokens, cookies, and personal data from logs.
- Verify webhook signatures and replay protection.
- Pin or review dependencies. A new dependency is a supply-chain decision.

A fuller checklist is in `references/security.md`.

## 6. Test
- Unit tests for pure logic and edge cases.
- Integration tests for the real boundary: the route, the command, the
  worker, the database.
- A temporary database or a transaction per test. Never the live database.
- Failure paths: invalid input, missing permission, conflict, timeout,
  partial failure, duplicate retry.
- The migration path from the previous schema.
- Run the full project suite, not only the new file.
- Start the service or run the CLI once and exercise the real path.

## 7. Observe
- Logs are structured enough to answer "what happened to this request?"
- Include a request or job id, but no secrets.
- Errors are actionable: what failed, where, and what to do next.
- If the project has metrics or health checks, update them with the new
  failure mode.
- A retry or fallback that hides a failure needs a log or metric of its own.

## Pitfalls
- String-built SQL, shell interpolation, or `shell=True`.
- Missing authorization on a nested object.
- A migration that works on an empty database but not on real data.
- N+1 queries and unbounded pagination.
- Blocking I/O inside an async handler.
- Swallowed exceptions and "success" responses that hide failure.
- Retry storms without jitter or a cap.
- Floating-point money and timezone-free timestamps.
- A new dependency for something the standard library already does.
- Tests that mock the boundary they are supposed to verify.

## Verify
The contract is written down. The data change has a migration and a
compatibility plan. The failure paths are tested. The full suite passes. The
service or CLI works on a real request. Logs contain enough to debug a
failure and nothing secret.
