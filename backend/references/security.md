# Backend security checklist

Security is a set of boundaries. Find each boundary, then check what crosses
it.

## Boundaries
- client to server;
- server to database;
- server to another service;
- server to the filesystem;
- job to tool;
- user input to a shell;
- uploaded file to a parser;
- webhook to handler;
- admin to ordinary user.

## Input
- Validate type, length, range, and format at the boundary.
- Reject unknown fields when the schema is strict.
- Do not trust a header, a hidden form field, or a client-supplied role.
- Normalize before comparing. Watch Unicode, case, and trailing whitespace.
- Limit request body size and nested depth.
- Treat file names and paths as hostile.
- Treat URLs as hostile.

## Injection
- SQL: parameterized statements only.
- Shell: argument arrays, never string interpolation.
- Templates: autoescape on, and do not mark user input safe.
- LDAP, XPath, and NoSQL: parameterize or escape with the library's API.
- Logs: do not let user input forge a new log line.
- CSV: escape formula-leading characters when the file will be opened in a
  spreadsheet.

## Authorization
- Authenticate at the edge. Authorize on every object.
- Check ownership, tenancy, and role on read and write.
- Do not rely on a route guard alone for an object-level action.
- A nested id must be checked against the parent, not trusted because the
  parent was checked.
- Admin actions are explicit and audited.
- Deny by default. A missing rule is a denial, not an allow.

## Files
- Resolve the path and verify it stays inside the allowed root.
- Reject symlinks that escape the root.
- Do not use the client's file name as the storage path.
- Limit size, type, and count.
- Parse untrusted files in a bounded process or sandbox where possible.
- Serve downloads with a safe content type and disposition.

## Outbound requests
- Allowlist destinations when the feature permits it.
- Block loopback, link-local, and metadata addresses for user-supplied URLs.
- Follow redirects only to allowed destinations.
- Set a timeout and a response size limit.
- Do not forward credentials to a destination the caller chose.

## Secrets
- Keep secrets in the environment, a keyring, or a secret store.
- Never commit a secret, log it, or put it in an error message.
- Do not put a secret in a URL query string.
- Rotate on exposure. Deleting the log line is not enough.
- Test fixtures use fake values that are obviously fake.

## Sessions and tokens
- Cookies are HttpOnly, Secure, and SameSite where appropriate.
- Tokens are scoped, expiring, and revocable.
- A logout invalidates the server-side session or token.
- Do not store a bearer token in local storage if an HttpOnly cookie works.
- CSRF protection matches the cookie and request model.
- Password reset and email verification tokens are single-use and expiring.

## Webhooks and callbacks
- Verify the signature with the provider's scheme.
- Reject stale timestamps.
- Deduplicate delivery ids.
- Process asynchronously and return quickly.
- Do not trust the payload until it is verified.

## Dependencies
- A new dependency is a supply-chain decision.
- Check the package name, maintainer, license, and recent activity.
- Pin or lock versions. Review lockfile changes.
- Do not run an install script from an untrusted package.
- Remove unused dependencies.

## Logging
- Log the event, the actor, the object, and the outcome.
- Never log passwords, tokens, cookies, or full request bodies by default.
- Redact personal data.
- Protect log access and retention.
- An audit log is append-only from the application's perspective.

## Review questions
- What is the worst thing a malicious caller can do here?
- Which boundary is unvalidated?
- Which object lacks an ownership check?
- Where can user input reach a shell, a query, a path, or a URL?
- Where is a secret stored or logged?
- What happens when a dependency is compromised?
