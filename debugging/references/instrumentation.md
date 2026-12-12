# Instrumentation and diagnosis

Use these when the failure is not visible from the error alone.

## Read the error completely
- The exception type and message.
- The first frame in your code, not only the last frame in the library.
- File, line, and the values that appear in the message.
- The exit code and the command that produced it.
- Warnings that appear before the failure.

A stack trace is a path, not a verdict. The line that raised is often not the
line that wrote the bad state.

## Instrument boundaries
For each component in the path, log:
- what enters;
- what leaves;
- the config or flag that changes behavior;
- the identity or tenant, if authorization is involved;
- the timing, for performance.

Then run once and see which boundary first has the wrong value. That boundary
is the suspect. Do not add logs everywhere at once.

Keep instrumentation temporary. Remove it before the final patch, or move it
to a debug flag.

## Trace the data backward
Start where the wrong value appears:
1. What produced this value?
2. What called it with that input?
3. Where did that input come from?
4. Continue until the source.

Fix at the source. A guard at the bottom hides the producer.

## Compare a working path
Find code that does the same kind of thing and works. Compare:
- inputs and defaults;
- config and environment;
- dependency versions;
- call order;
- error handling;
- the shape of the data.

The difference is the hypothesis space.

## Git bisect
Use it when:
- the bug is deterministic;
- the range of commits is known;
- a test can answer good or bad.

Start with a known good commit and a known bad one. Automate the check if you
can. The first bad commit is evidence, not necessarily the whole cause.

## Flaky failures
- Measure the rate before changing anything.
- Identify the shared resource: time, port, file, database row, global state,
  network, thread, or random seed.
- Run the failing path in a loop, in parallel, or under load.
- Add timestamps and sequence numbers to logs.
- Check for order dependence: run the test alone, then with the full suite.
- Do not "fix" a flake with a sleep unless time is genuinely the missing
  condition. Prefer a condition-based wait.

## Races and concurrency
- Log the event order and the actor or thread.
- Look for shared mutable state without a lock.
- Check whether a read and a write assume the same snapshot.
- Reproduce with more concurrency, not less.
- A lock that is held across an await or a network call is a suspect.
- A queue that can grow without bound is a suspect.

## Performance regressions
- Measure the baseline with the same input and environment.
- Separate CPU, wall time, allocations, I/O, and lock wait.
- Profile before optimizing.
- Look for N+1 queries, repeated work, unbounded lists, and blocking calls.
- Compare the slow path to the fast path with the same data.
- Change one thing and re-measure.

## Memory and resource leaks
- Watch the growth over repeated runs, not one sample.
- Check listeners, subscriptions, timers, file handles, subprocesses, and
  caches.
- Force cleanup and see whether the resource is released.
- A cache without a bound is a leak with good intentions.

## Assertions and probes
- Prefer a failing assertion over a printed value. It stops at the right
  place.
- A probe should answer one question. Remove it after it answers.
- Do not leave debug output in production paths.
- A test that asserts on a mock's calls proves the mock, not the behavior.
  Assert on the observable result where possible.

## When you are stuck
- Re-read the original symptom. You may be fixing a different bug.
- Check the environment: versions, paths, permissions, locale, timezone.
- Reduce to the smallest program that still fails.
- Ask what would have to be true for the failure to be impossible.
- Get a second reader. Explain the path out loud from the input to the
  failure.
