# Data, schemas, and migrations

Data outlives code. Treat schema changes as the highest-risk part of a
backend change.

## Model the questions
- What questions will the data answer?
- What is the access pattern: list, lookup by id, filter, aggregate, range?
- What is the write pattern: create, update, delete, bulk import?
- What is the expected growth?
- What must be consistent in one transaction?

Indexes follow access patterns. A table with no query plan is a table that
will be scanned.

## Schema rules
- Primary keys are stable and opaque.
- Foreign keys have a delete policy. "No policy" is a decision.
- Unique constraints enforce uniqueness in the database, not only in code.
- Nullable columns have a meaning. "Unknown" and "empty" are different.
- Timestamps are stored with a zone or in UTC with an explicit convention.
- Money is stored as an integer minor unit or a decimal, never a float.
- Enums are either constrained in the database or validated in one place.
- Soft delete is a product decision, not a default. If used, every query
  must know about it.
- A JSON column is for genuinely schemaless data, not for avoiding a schema.

## Transactions and concurrency
- Know the isolation level. Do not assume serializable.
- A read followed by a write needs a guard if another writer can interleave.
- Use optimistic concurrency (version or updated_at) when conflicts are
  possible.
- Keep transactions short. Do not call a network service inside one.
- A deadlock is a retry, not a crash. Bound the retries.
- A background job that updates rows needs a claim or lease that survives a
  crash.

## Migrations
Every migration answers:
1. What changes?
2. Can it run on the existing data?
3. What happens to readers and writers during the change?
4. How is it rolled back?
5. How is it verified?

Rules:
- Migrations are ordered, idempotent where possible, and committed with the
  code that needs them.
- Add columns before code reads them. Remove code before dropping columns.
- Backfill in batches. Do not lock a large table in one update.
- A destructive change needs a backup, a restore test, and a stated rollback.
- Test the migration from the previous schema, not only on a fresh database.
- Run a foreign-key check after a table or column drop.
- Keep the old and new shape compatible during a rolling deploy.

## Queries
- Add a limit even when the result is small today.
- Use the index. If the query cannot use one, say why.
- Avoid N+1 access. Fetch the relation in one query or batch.
- Avoid `select *` in production paths that only need a few fields.
- A count on a large table is a product decision, not a free query.
- A search feature needs a plan: full text, trigram, or a search service.
- Explain the query plan for the slow path.

## Caching
- A cache needs an invalidation rule and a maximum age.
- Cache the expensive, read-heavy, tolerant data.
- Do not cache authorization decisions longer than the permission change.
- A cache miss must not stampede. Use a lock or single-flight.
- A stale cache is a correctness bug, not a performance detail.

## Backups and recovery
- A backup that has never been restored is a hope.
- Know the recovery point and recovery time.
- Test restore on a copy, not the live database.
- A destructive migration has a pre-image or a snapshot.
- Keep the restore command in the runbook.

## Review checklist
- Does the schema enforce the rules the code assumes?
- Is there an index for every real query?
- Is every list bounded?
- Can two writers conflict? What happens?
- Does the migration work on real data?
- Is there a rollback?
- Is the backfill batched and restartable?
- Is money exact and time zoned?
- Is a soft delete or JSON column hiding a schema problem?
