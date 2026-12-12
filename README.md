# my-skills

Personal agent skills for OpenCode and Claude-compatible agents. Each skill is
a directory with `SKILL.md`, optional `references/` and `scripts/`, and a
`## Requirements` section.

## Skills

| Skill | Use |
|---|---|
| `frontend` | Build, change, or review browser UI: system, states, accessibility, and verification. |
| `design` | Choose and critique visual direction: hierarchy, type, color, layout, motion, and copy. |
| `writing` | Write docs, PR descriptions, review write-ups, emails, UI copy, and errors in plain, specific language. |
| `backend` | Build servers, APIs, CLIs, databases, jobs, and migrations. |
| `debugging` | Reproduce, trace, and fix a failure before changing code. |
| `code-review` | Review a diff, PR, or agent's work for correctness, security, data loss, tests, and fit. |

## Install

All skills, live from this checkout. Add this to `opencode.jsonc`:

```json
{
  "skills": { "paths": ["/path/to/my-skills"] }
}
```

Pick and choose:

```sh
python install.py list
python install.py check
python install.py install --all
python install.py install --only frontend,code-review
python install.py install --only design --target .opencode/skills
python install.py install --all --target claude --copy
```

Use `python3` instead of `python` if that is how Python 3 is installed.
`--target` is `opencode` (default), `claude`, `agents`, or a path. The default
mode is a symlink on macOS/Linux and a copy on Windows; `--link` and `--copy`
override it. `--force` replaces an existing skill (backing up real
directories), `--prune` removes links into this repo that are no longer
selected or whose source is gone, and `--dry-run` previews changes.

If you use `skills.paths`, remove it before installing selected skills, or the
same skill loads twice. `install.py` uses only the Python 3 standard library
(3.10+). If Python is not available, copy or symlink a skill directory into
your agent's skills directory directly.

## Requirements

| Skill | Required | Optional | Fallback |
|---|---|---|---|
| `frontend` | none | Python 3.10+, Playwright + Chromium for `check_page.py` | Agent browser tool |
| `code-review` | `git` | `gh`, project test/lint commands | User supplies the diff |
| `debugging` | Project runtime and test command | debugger, profiler, logs | Closest available evidence; state the gap |
| `backend` | Runtime, package manager, DB/migration tools | container or local service | Stub the service; state the gap |
| `design` | none | browser/screenshot tool | Review the rendered output in preview |
| `writing` | none | none | — |

## Provenance

See [SOURCES.md](SOURCES.md).
