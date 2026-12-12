---
name: writing
description: "Write or edit docs, READMEs, commit messages, PR descriptions and review write-ups, emails, posts, UI copy, and error messages in plain, specific language. Use when the output is prose for a reader, not an assistant's chat voice."
tags: [writing, docs, copy, communication]
---

# writing

## When to use
The deliverable is prose for a reader: a README, a design doc, a commit
message, a PR description or review write-up, an email, a post, UI copy, an
error message, or a report.

This does not own an assistant's chat voice. A project-specific voice guide
wins for chat. When writing in someone's voice, match their samples and the
target surface. For visual hierarchy or layout, use `design`; this skill owns
the words.

## Requirements
- No runtime dependencies.

## 1. Name the reader and the job
- Who reads this?
- What do they already know?
- What should they do or understand after reading?
- Where will they see it: terminal, browser, inbox, phone, printed page?
- How long can it be before they stop?

If the reader or the job is unclear, ask once. A document for everyone is a
document for no one.

## 2. Gather facts from the source
Read the code, the diff, the issue, the data, or the transcript. Do not write
from memory. Mark anything you could not verify instead of smoothing it over.

A claim in prose is the same as a claim in chat: it needs a source. If you
cannot source it, say so or leave it out.

## 3. Outline before drafting
- Answer first: the thing the reader came for.
- Then the evidence or the steps.
- Then the next action, the risk, or the open question.

One idea per paragraph. If a paragraph changes subject halfway, split it.

## 4. Draft plainly
- Active voice by default.
- Concrete nouns and verbs. "The worker retries three times" beats "retry
  behavior is implemented."
- Short sentences, but vary the rhythm. A stack of clipped sentences reads
  like a machine.
- One term per concept. Do not alternate synonyms to sound varied.
- Cut throat-clearing: "It is important to note," "In today's world," "As we
  all know."
- Cut meta-commentary: "In this section, we will..." Just do it.
- Cut hedges that hide a decision: "might," "could potentially," "seems to."
  Say what is true and what is unknown.
- Keep the reader's language. Do not rename their concepts.

## 5. Cut
After the draft, remove:
- the first sentence if it only announces the topic;
- one sentence per paragraph;
- any adjective that does not change the meaning;
- any sentence that repeats the heading;
- any closing offer or summary that adds nothing.

If a section can be a list, use a list. If a list can be three bullets, do not
write a page.

## 6. Match the surface
- **README:** what it is, why it exists, install, run, configure, verify.
- **Commit:** imperative subject, why in the body, one logical change.
- **PR:** problem, what changed by file or module, verification, and reviewer
  notes. See `references/pr.md`.
- **Review write-up:** findings by severity, what was verified, and the
  disposition at the end. See `references/pr.md`.
- **Email:** subject with the ask, one clear request, deadline, next step.
- **Post:** one idea, a concrete opening, no throat-clearing, no engagement
  bait.
- **UI copy:** verb-first actions, sentence case, one term per concept,
  errors that say what happened and what to do.
- **Docs:** task-oriented, exact commands, expected output, one path for the
  common case.
- **Error message:** what happened, why if known, what to do next. No
  apology, no vagueness.

Details and templates are in `references/artifacts.md`.

## 7. Remove AI tells
Read `references/ai-tells.md`. The common ones:
- "It's not just X, it's Y."
- "Not only X, but Y."
- "In today's fast-paced world."
- "Seamless," "robust," "leverage," "delve," "landscape," "tapestry."
- Rule-of-three padding.
- Em-dash overuse.
- "Let's dive in," "Hope this helps," "As an AI."
- A closing paragraph that summarizes what the reader just read.
- Explaining the obvious before the point.

A single one is not fatal. A pattern of them is the tell.

## 8. Verify
- Read it aloud. If you run out of breath, split it.
- Check every claim against the source.
- Run every command you wrote.
- Open every link you cited.
- Check names, versions, dates, and numbers.
- Ask whether the reader can act after one read.
- Remove one more sentence.

## Pitfalls
- Writing to sound impressive instead of to be understood.
- Burying the answer under context.
- Repeating the same point in three registers.
- Using a thesaurus instead of a clear word.
- Copying the source's structure instead of the reader's task.
- Inventing a result, a quote, a date, or a command.
- Writing UI copy that describes the system instead of the person's action.
- Ending with an offer the reader did not ask for.

## Verify
The reader knows what this is, why it matters, and what to do next. Every
claim traces to a source. Every command runs. The prose has no unexplained AI
tells, and the piece is shorter than the first draft.
