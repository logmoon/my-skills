# my-skills

Personal collection of agent skills for OpenCode and Claude-compatible agents.

## Skills

| Skill | Use |
|---|---|
| `frontend` | Build, change, or review browser UI: system, states, accessibility, and verification. |
| `design` | Choose and critique visual direction: hierarchy, type, color, layout, motion, and copy. |
| `writing` | Write docs, PRs, emails, UI copy, and errors in plain, specific language. |
| `backend` | Build servers, APIs, CLIs, databases, jobs, and migrations. |
| `debugging` | Reproduce, trace, and fix a failure before changing code. |
| `code-review` | Review a diff for correctness, security, data loss, tests, and fit. |
| `exam-revision-guide` | Build an intuition-first HTML revision guide from course material. |

Each skill is a directory with `SKILL.md` and optional `references/` and
`scripts/`.

## Install

Copy or symlink a skill directory into an agent skills directory
(`~/.config/opencode/skills/` for OpenCode), or register this repository in
`opencode.json`:

```json
{
  "skills": { "paths": ["/path/to/my-skills"] }
}
```

Claude-compatible setups load skills from `~/.claude/skills/` or
`~/.agents/skills/`.

## Requirements

- `frontend`: optional `playwright` for `scripts/check_page.py`; otherwise use
  your agent's browser tool.
- `exam-revision-guide`: `python-pptx` for `.pptx` extraction and
  `beautifulsoup4` for the HTML validator.

## Provenance

See [SOURCES.md](SOURCES.md).
