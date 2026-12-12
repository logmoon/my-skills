# Sources and provenance

These skills are personal procedures. External skills and research informed
their structure, checklists, and failure modes. No source text is copied
verbatim.

## Lineage

| Skill | Sources consulted | Use |
|---|---|---|
| `design` | Anthropic `frontend-design` (source-available), Refactoring UI (book), Impeccable (Apache-2.0), Material Design 3 guidance, Vercel Web Interface Guidelines | Ideas and structure only |
| `frontend` | Anthropic `frontend-design` and `webapp-testing` (source-available), Vercel Web Interface Guidelines, Impeccable (Apache-2.0), Refactoring UI (book) | Ideas, checklists, and the browser-verification shape; original prose and script |
| `backend` | Backend, API, and database skill packs (various licenses), OWASP guidance | Ideas and checklists only |
| `debugging` | Superpowers `systematic-debugging` (MIT), Matt Pocock `diagnosing-bugs` (license per upstream) | Phase structure and stop rule; rewritten |
| `code-review` | Superpowers review skills (MIT), Sentry-style review practice, OWASP guidance, Vercel interface rules | Review axes, severity, and evidence format; original prose |
| `writing` | Vercel writing guidelines, plain-writing guidance, Strunk's rules (public domain) | Principles and surface rules; original prose |

`exam-revision-guide` is an original procedure.

## Merge rules

- One owner per trigger. Overlapping sources were merged, not stacked.
- Keep invariants and failure modes. Drop tutorials, tool-specific commands,
  and motivational prose.
- Rewrite external text. A checklist can be inspired by a source; the words
  and examples are ours.

## Adding a source

1. Read the skill and its support files.
2. Check the license. If it is not permissive, use the ideas only.
3. Identify the one procedure it owns. If a skill already owns that trigger,
   patch the owner instead.
4. Keep the non-obvious part. Drop what a competent model already knows.
5. Add the source and license here.

## Security

Treat an external skill like a dependency: read its scripts, do not install
one that asks for credentials or broad filesystem access, and do not copy
secrets or exfiltration paths.
