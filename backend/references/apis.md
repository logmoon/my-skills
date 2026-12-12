# API and CLI contracts

A backend change is a contract with something that is not in the room. Write
the contract down before the implementation invents one.

## Contract worksheet
- Who calls this: a browser, another service, a CLI user, a scheduled job?
- What do they send: fields, types, ranges, required or optional?
- What do they get: the success shape, the empty shape, the error shape?
- What are the limits: page size, payload size, timeout, rate?
- What does a caller retry, and what is safe to retry?
- What happens when two callers act at once?
- What changes are breaking, and how is a client migrated?

## HTTP and RPC
- Use the status code that matches the outcome. Do not return 200 with an
  error object.
- Client errors: bad input, missing auth, forbidden, not found, conflict,
  rate limited. Server errors: the server could not do its job.
- Error bodies are stable and machine-readable: a code, a human message, and
  optionally field details.
- Do not leak stack traces, SQL, file paths, or secrets in an error.
- Validate the body, query, and path. Reject unknown fields when the schema
  is strict.
- Pagination has a stable cursor or offset, a page size, and a total or
  `has_more` when the client needs it.
- Sorting and filtering are explicit. Do not let an arbitrary field name
  become SQL.
- Idempotency keys belong on create and retryable write endpoints.
- Version or evolve the API deliberately. A removed field is a breaking
  change.
- Rate limits are documented and return a retry hint.

## CLI
- `--help` explains the command and every flag.
- Exit 0 on success, non-zero on failure. Errors go to stderr.
- Machine-readable output is available when the command will be scripted.
- Destructive commands require an explicit flag or confirmation.
- A dry-run mode exists for anything that changes many records.
- The command is composable: it reads a path or stdin, writes stdout, and
  does not depend on the current directory unless it says so.
- Signals and Ctrl-C are handled. Do not leave a half-written file or a lock.

## Auth
- Authenticate at the edge. Authorize at the object.
- Do not let a caller choose their own identity through a body field.
- Session, token, and cookie rules match the existing system. Do not invent a
  second auth path.
- A permission failure is not a 404 unless the existence itself is private.
- Admin and owner paths are explicit and audited.

## Timeouts, retries, and idempotency
- Every outbound call has a timeout and a budget.
- Retry only transient failures. Do not retry validation errors or 4xx
  responses.
- Use exponential backoff with jitter and a cap.
- An idempotency key must survive the first attempt. Store the result, not
  just the request.
- A retried write must produce the same end state, not a duplicate row.
- A webhook consumer must tolerate duplicate delivery.

## Observability
- One request or job id follows the work through logs.
- Log the outcome, duration, and the slow or failed dependency.
- Do not log request bodies by default. If you must, redact secrets and
  personal data.
- Count retries, fallbacks, queue depth, and failures.
- A health check tests the dependencies the service actually needs.
- An alert needs an owner and an action. A metric nobody acts on is noise.

## Review checklist
- Does the input validation cover the real edge cases?
- Is every error path mapped to a stable response?
- Is authorization checked for every object?
- Are limits present on every list and query?
- Is every retry safe?
- Is the empty result defined?
- Is the change backward compatible for existing clients?
- Can a caller tell what happened from the response alone?
