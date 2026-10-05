# Designing the guide's presentation

There is no fixed template. The visual language and component set should
come from the subject and the source material, so the guide reads like it
was made for this course rather than poured into a generic mold. This file
is a menu of options and a quality bar, not a contract. Use what fits,
invent what's missing, ignore what doesn't.

## Read the source for signals

| What the material contains | What it suggests |
|---|---|
| Formulas, derivations | Real math typesetting (KaTeX/MathJax, or carefully hand-rendered HTML), derivations broken into steps with later steps hidden |
| Code, configs, CLI output | Monospace blocks, good-vs-bad pairs, annotated lines |
| Diagrams, anatomy, circuits, flowcharts | Reserved figure slots with captions describing what the original shows; inline SVG only when confident; disclose what couldn't be reproduced |
| Processes, protocols, procedures | Visibly ordered step sequences, distinct from ordinary prose |
| Multiple similar variants | Comparison tables (with horizontal scroll or a restructured fallback on narrow screens) |
| Timelines, history, dates | Timeline or ordered treatment, grouping by era/topic |
| Laws, case law, definitions, terminology | Definition cards or case tables; quote examinable wording verbatim |
| Vocabulary, conjugation, grammar | Paired tables, example sentences with hidden translations |
| MCQ exams | Hidden-answer question banks: attempt first, then reveal |
| Essay exams | Model outlines / structures, thesis + evidence skeletons |
| Problem-solving exams | Worked reasoning with each next step hidden until attempted |
| Dense argumentative prose | Generous typography, key theses called out, argument maps |

Exam format (step 6) is as much a design signal as the slide content: a
guide for an MCQ exam and a guide for an essay exam should not look the
same.

## Requirements that always hold

- Single self-contained `.html` file, no build step, opens by double-click.
- Core content readable with no network. CDN assets (math, fonts,
  highlighting) are allowed but must degrade gracefully.
- Responsive: readable at ~360px wide; tables scroll or restructure, never
  clip; nothing depends on hover to be understood.
- Print-legible: assume a student prints it. Dark themes need an inverted
  or lightened print stylesheet (or just design light).
- Accessible: sufficient contrast, semantic headings, meaningful link text,
  never color alone to convey meaning. Hidden answers stay hidden on paper,
  so make sure a print still contains the answers or a pointer to them, or
  say explicitly that it doesn't.
- Active recall: every exam question's answer hidden until the student
  attempts it. `<details>/<summary>` is the zero-dependency default.
- Navigation proportional to length: a TOC/sidebar earns its place in a
  long guide and is clutter in a short one.
- One internal vocabulary: once a pattern (callout, comparison, step list,
  question card) is styled, reuse the same markup for it everywhere.

## Restraint and rhythm

A guide becomes a chore when every section uses every device. Format is
seasoning:

- Prose is the default. A paragraph explains; a box interrupts. Interrupt
  only when the content is genuinely a warning, a definition, or a worked
  procedure.
- One or two devices per screenful. Never stack a callout, a table, and a
  collapsible in a row.
- Not every section follows the same cadence. Vary how sections open and
  end; sameness reads as a template even when each section works alone.
- No badges, point values, or course codes on ordinary headings. Meta
  labels belong in the appendix, not on the learning path.
- Whitespace is part of the design. Short paragraphs with room around them
  are easier to return to than dense pages.
- When in doubt, write a paragraph instead of adding a component. Fun
  comes from clarity and momentum, not decoration.

## Recap layer (optional)

A recap layer is a five-minute reference pass for a reader short on time:
the guide's key facts in compressed form, each block linked to the section
that explains it. It is optional and the user chooses placement, top for
cramming or end for review.

It must hold to a few integrity rules:

- Compression, not a second telling. The same facts in fewer words, with
  no explanation and no examples beyond a word.
- No new facts and no practice questions.
- Every block points back to its section.
- Bounded: about a five-minute read, roughly a tenth of the guide.
- Acronyms are re-expanded when the recap opens the guide.
- Printable and contrast-safe, like the rest of the guide.

The form is the designer's choice: cards, a compact table, a definition
list, columns, whatever fits the guide's own visual language. Dense layouts
are appropriate here, so the prose-first rule above does not apply to this
layer. One note: if every row uses bold labels, the validator's
bold-density warning may fire. That warning is a heuristic and a recap is
a legitimate exception; either accept it or label rows without bold.

## Quality bar (self-check before delivering)

- Does every visual choice trace back to the material (math typeset, code
  highlighted, diagrams captioned), or is some of it generic decoration?
- On a phone: no clipped tables, no unreadable code, no hover-only content.
- Printed in black and white: still decipherable. Contrast, borders, and
  state conveyed by more than color.
- Could the student answer every exam question from memory before revealing
  it? Are the answers reasoned, not just the conclusion?
- Is the component vocabulary consistent from the first chapter to the last?
- Could you read any paragraph aloud without wincing at a stock phrase, in
  the guide's own language?
- If a recap layer exists, could it be read alone in the five minutes it
  promises, with every block pointing to its section?
