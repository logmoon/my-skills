# my-skills

Personal collection of agent skills.

## exam-revision-guide

Builds an intuition-first HTML revision guide from course materials, weighted
toward what the student's exams test.

The skill maps concept dependencies before writing, so the guide follows a
learning order instead of slide order. Practice questions come only from real
exam papers or slide activities, and answers stay hidden for self-testing.
An optional five-minute recap layer supports last-minute revision.
The visual design is chosen per guide from the source material, so formulas,
code, diagrams, and case law each get a fitting treatment. A validator checks
structure, accessibility, and prose style before delivery.

### Install

Copy or symlink `exam-revision-guide/` into an opencode skills directory
(`~/.config/opencode/skills/`), or register this repo in `opencode.json`:

```json
{
  "skills": { "paths": ["/path/to/my-skills"] }
}
```

Claude-compatible setups load it from `~/.claude/skills/` or
`~/.agents/skills/`.

### Usage

Ask for a revision guide with the course files available, for example:
"build me a revision guide from these slides and past exams".

### Requirements

- `python-pptx` for `.pptx` extraction
- `beautifulsoup4` for the HTML validator

### Layout

- `exam-revision-guide/SKILL.md`: workflow, voice rules, question policy
- `exam-revision-guide/references/design_guidelines.md`: presentation menu and quality bar
- `exam-revision-guide/scripts/`: extraction and validation scripts
