# my-skills

Personal collection of agent skills for OpenCode and Claude-compatible agents.

## Skills

### frontend

Build, change, or review browser UI in any stack. It covers system discovery,
layout and state planning, accessibility, responsive behavior, and real-browser
verification. The consistency audit catches repeated facts, report-mode UI, and
agent internals leaking into the product.

- `frontend/SKILL.md` — workflow and quality bar
- `frontend/references/` — consistency, accessibility, and verification checks
- `frontend/scripts/check_page.py` — Playwright screenshot, console, and network evidence

### exam-revision-guide

Build an intuition-first HTML revision guide from course materials, weighted
toward what the exams test. It maps concept dependencies before writing, so the
guide follows a learning order instead of slide order. Practice questions come
only from real exam papers or slide activities, and answers stay hidden for
self-testing. The design is chosen per guide from the source material. A
validator checks structure, accessibility, and prose style before delivery.

- `exam-revision-guide/SKILL.md` — workflow, voice rules, question policy
- `exam-revision-guide/references/design_guidelines.md` — presentation menu and quality bar
- `exam-revision-guide/scripts/` — extraction and validation scripts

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

- **frontend:** optional `playwright` for `scripts/check_page.py`; otherwise use
  the agent's browser view. The visual-direction and diff-review handoffs
  reference the companion `design` and `code-review` skills when available.
- **exam-revision-guide:** `python-pptx` for `.pptx` extraction and
  `beautifulsoup4` for the HTML validator.
