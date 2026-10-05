---
name: exam-revision-guide
description: Build an intuition-first HTML exam revision guide from a student's course materials (slides, notes, any format) cross-referenced against their past exams. Use whenever a user wants to revise/study for an exam or test from their own course content, asks for a "revision guide", "study guide", "fiche de révision", or similar, especially when they emphasize understanding concepts over memorizing facts/flashcards/summaries, or when they have past exams/corrections they want the material weighted against. Always trigger this for any "help me prepare for my exam using these slides/PDFs" type request, even if the user doesn't use the words "revision guide" explicitly.
---

# Exam Revision Guide Builder

Turns scattered course materials into a single styled HTML study guide, built
to develop intuition about the subject rather than memorize isolated facts,
and weighted toward what the student's actual past exams test.

## Core philosophy

The point of this skill is NOT to summarize slides. A summary or flashcard
deck treats a subject as a pile of facts to recall. This skill instead:
- Explains *why* a concept exists / what problem it solves, before stating it
- Builds causal chains and comparison logic (X vs Y, this leads to that)
- Ties every key idea back to how it's actually tested, with real reasoning
  shown, not just the answer
- Flags common confusions/traps explicitly, since those are usually where
  exam points are lost

If a user explicitly asks for flashcards or a plain summary instead, that's
a different task, and this skill's approach should not be forced on them.

## Voice and prose

The reader is a tired student, on a phone, the night before. The guide
should feel like a sharp friend explaining the subject. Style is not
decoration: most of what makes study material exhausting is prose that
performs instead of explains.

The guide is written in the language of the course materials. The rules
below are about rhetorical shapes, not about specific words, so they apply
in every language. Examples are in English; the shape is the rule. When
working in another language, name the equivalent stock phrases in that
language before writing, and enforce them there too.

Punctuation:
- Never use an em-dash or en-dash as sentence punctuation, in generated
  guides or in this skill's own text. Use commas, colons, parentheses, or
  a new sentence.
- Hyphens inside compound words are fine.

Banned shapes. The guide's own prose must not contain them (verbatim
quotes from sources are exempt):
- Antithesis as a punchline: "It's not X, it's Y", "It's not about X,
  it's about Y".
- "Not just X, but Y".
- Postponed negation used for effect: "you measure relevance, not
  numbers."
- Cleft openers: "What matters is...", "What you need to understand
  is...". State the thing directly.
- "That's where X comes in", "that's exactly what...", "and that's when
  everything changes".
- Meta-summary labels: "In short", "Put another way", "To sum up", "The
  key takeaway", "Keep in mind".
- "Imagine", "think about it", rhetorical "What if...?" openers.
- Rule-of-three padding: three adjectives or three parallel clauses where
  one idea was meant.
- Anthropomorphizing: "the course likes to emphasize", "the brief wants",
  "the definition tells us".
- Coaching imperatives woven through explanations ("quote this word for
  word", "go after these points"). Direct address belongs in explicit
  practice or tip boxes, not inside the explanation itself.

Positive rules:
- One idea per paragraph. If a paragraph changes subject halfway, split it.
- Vary sentence openings and lengths. Several consecutive sentences built
  the same way (subject, verb, colon, explanation) read as machine output
  even when each sentence is fine.
- Concrete before abstract: the situation or example first, then the
  concept that names it.
- Bold marks a term being defined, not the start of a sentence. A page
  where most paragraphs open with a bold label reads like a form, not a
  guide.
- Write to be understood, not to be complete. When in doubt, cut.
- A recap layer may use fragments, lists, or tables instead of full
  sentences. The dash rule and the banned shapes still apply there.

Terminology:
- Expand every acronym and course-specific term at its first use, in plain
  words, half a sentence at most. "The WHO (the UN agency responsible for
  international public health)" is enough. A reader should never meet an
  abbreviation before knowing what it means.
- If the course and the wider literature use different acronyms for the
  same concept, expand the course's form at first use and give the widely
  used English equivalent once.
- A recap layer that opens the guide re-expands the acronyms it uses,
  since some readers start there. That bounded duplication is intentional.
- Never name a section with a course code ("II-3", "Unit 4-A"). Name it
  with the idea; keep the code as a small cross-reference when it helps
  the reader find the matching slide.
- Assume the reader has the course slides but has not memorized the
  brief, the rubric, or the course's numbering. No forward references to
  terms that get defined later.

## Flow

### 1. Intake: see what's actually available
List everything uploaded. Course materials can be any format (pptx, pdf,
docx, slides, notes). Check for file-reading / pptx / pdf / docx skills as
needed for the actual format involved. This skill does not replace those,
it orchestrates them.

If the corpus is large (many files, or decks/PDFs that look huge), check
sizes first (`du -h`) to pick an extraction strategy (see step 4). For a
handful of normal-sized files, just read them.

### 2. Ask about past exams if none were provided
Past exams/corrections are the single highest-value input this skill uses.
They tell you what's actually tested, not just what's in the slides. If the
user hasn't provided any, explicitly ask whether they have any before
proceeding. They're preferred but not required; if truly unavailable,
proceed from course content alone and say so honestly in the final output
(don't fabricate exam-style framing without real exam evidence behind it).

If exams ARE provided as PDFs/images and they're small enough to land
directly in context (common for exam papers), just read them normally;
don't waste tool calls re-extracting text that's already visible.

### 3. Note the presentation constraints (but don't design yet)
There is no bundled template. The guide's visual language is chosen later
(step 7) from the actual source material, so it can fit the subject. What
belongs here is only the constraints that always hold:

- If the user provides an HTML template, example, or explicit style
  preference, that wins: read its `<head>` for CSS variables, extract its
  class vocabulary (`grep -o 'class="[^"]+"'`), and read one full section
  to see the component pattern in practice. Follow it rather than inventing
  a competing design.
- Otherwise, make no visual decisions yet. You don't know the material's
  shape (formulas? diagrams? code? case law?) until step 4, and the design
  should follow from that rather than from a generic default.

Regardless of what's chosen, every guide must end up as a single
self-contained HTML file with no build step, responsive down to phone
width, legible when printed, and readable with reasonable contrast. The
course materials' language is the right signal for `<html lang>`, `<title>`,
and UI strings, not the user's name, location, or the language of this
conversation.

### 4. Extract course content and build per-chapter digests
For pptx specifically, use `scripts/extract_pptx_text.py <file>` to pull
just text/tables/notes, and never dump raw XML or full binary content into
context. For other formats, use the relevant skill's recommended extraction
method. Extract each source once, and never re-extract content that's
already in context.

While extracting, build a compact per-chapter digest as you go: the major
concepts and key definitions/formulas at minimum. Steps 5 and 6 work from
this digest, so it has to be real rather than a half-remembered skim.

How much full text to hold depends on the corpus, and you can judge it
better than a fixed size rule. For a normal course's worth of slides and
PDFs, keep the extracted text in context: steps 5 and 6 need the global
view, and re-reading later costs more (in time and coherence) than the
tokens saved. For a genuinely huge corpus (many decks, hundreds of pages),
park the full extracted text in scratch files, keep the digests in context,
and open a chapter's full text when building that chapter. Read it, don't
re-extract it.

Identify the true chapter/topic map before assuming filenames match
content; similarly-named files can cover different material across
terms/years (e.g. revised editions, retired chapters reused for a different
topic). Spot-check the first few slides of ambiguous files to confirm
before committing to a build order.

`extract_pptx_text.py` flags slides it suspects are diagram/image-only (low
text relative to image/diagram shape count). The flags print like
`[[FLAG: ...]]`. Don't ignore them; put the flagged slides into their
chapter's digest as you extract, so step 10's disclosure is based on a real
list rather than a vague gesture at "some diagrams might be missing."

Also record presentation signals in the digest for step 7: does the
material carry formulas/derivations, code, diagrams or image-only slides,
data/charts, timelines, vocabulary/conjugation, dense argumentative prose?
Together with the exam format found in step 6, these determine what the
guide's visual approach should be.

When the slides reference something they do not explain (a standard, a
list, a law, a study, a name), do not fill the hole from memory. If the
environment offers a web search or fetch tool, use it to verify the gap
and record what you checked. Prefer primary or authoritative sources and
paraphrase; never copy passages. Two limits: the course wins (where the
slides state a definition or framing, keep theirs even if the web
disagrees), and search fills gaps only (it never adds topics, examples,
or depth the course does not ask for). If no search tool exists, mark the
gap as reconstructed from general knowledge so step 10 can disclose it.

### 5. Map concept dependencies across the whole guide, before writing anything
This is the step that makes the guide a cohesive, learnable thing instead
of a chapter-shaped container for facts. Do it explicitly, as its own pass,
producing a real list, not as a vibe held in mind while writing.

**The problem this solves:** course materials are organized by the
source's own structure (lecture order, chapter numbering), which is not the
same as the order a learner actually needs to encounter ideas in. A concept
that's "chapter 6, slide 3" in the source might only make sense if the
reader already understands something that's "chapter 3, slide 9." Building
in source order silently assumes the source's organization already matches
the dependency order. Usually false, and the mismatch is exactly what
makes a guide feel like disconnected facts instead of one flowing idea.

Work from the per-chapter digests (or the full extracted text when it
fits). The dependency map spans the whole corpus, and a chapter-at-a-time
view will miss exactly the cross-chapter dependencies this step exists to
catch.

**How to do it:**
1. After extracting all chapters (step 4), list every major concept across
   the *entire* corpus, not just within a chapter.
2. For each concept, ask: what does a reader need to already understand
   for this to make sense, not just be stateable? Be specific. "Needs
   asymmetric crypto" is too coarse; "needs to have already felt the MITM
   problem in plain asymmetric crypto, so a certificate reads as the
   answer to a felt problem rather than an arbitrary add-on" is the right
   granularity.
3. This produces a dependency graph. Topologically sort it: a concept
   only appears after everything it depends on. Where the graph has no
   strict requirement between two concepts (genuinely independent), source
   order or exam-frequency can break the tie.
4. This sort may cross chapter boundaries (a concept the source treats as
   "chapter 6" may need to move earlier, or a chapter may need internal
   reordering of its own sections). That's expected and correct, not a
   sign something went wrong.
5. Write this dependency-ordered concept list down explicitly (a scratch
   note is fine, it doesn't need to ship to the user) before starting to
   write any chapter content. This is the actual build order for step 8,
   not the source's chapter numbers.

**Don't lose the source's own structure entirely:** if the dependency
order diverges meaningfully from the course's chapter numbering, keep a
one-line mapping the reader can use to cross-reference back ("this section
corresponds to your course's Chapter 6"). A student still needs to relate
the guide back to their lectures and to whatever a professor refers to by
chapter number. Divergence is fine; losing that connection back to the
source isn't.

### 6. Cross-reference the exam evidence (if available)
Separate the evidence by kind, because each kind licenses different things:

- **Past exams and corrections**: the real thing. Scan them for questions
  that map to each concept in your dependency map (a concept can span or
  recombine source chapters, so scan per concept, not per chapter). Note
  which concepts get tested repeatedly, common wrong-answer traps, and
  companion concepts the exams test but the slides never state outright
  (sensitivity/specificity, classification edge cases). These produce the
  strongest practice questions.
- **Slide activities and TD questions**: also real, and also usable as
  practice questions, marked with their origin.
- **A brief, rubric, or grading grid**: weighting only. It tells you what
  to emphasize and where the points are, but it is not evidence of what
  was ever asked. Never reconstruct questions from it, not even labeled
  "type soutenance" or "probable". If a rubric is the only evidence, the
  guide gets few or no practice questions, and says why.
- **Nothing**: no questions at all. State plainly in the guide that
  practice questions were left out because no past questions were
  available.

A practice question's answer is a retrieval check, not a second lesson:
three or four sentences, pointing back to the section that explains the
concept. If an answer is just the section reworded, delete the question.
One home per question. If a recap bank genuinely helps, it links to the
questions in place and never duplicates their text.

Also track the inverse: major topics in the slides that appear in NONE of
the provided exams or activities. Exam evidence is a sample, not a
syllabus. A central concept the evidence has not covered yet is not safe
to skip or de-emphasize. Note these so step 10 can flag them
specifically, rather than the guide silently training the student to the
shape of previous exams.

### 7. Choose the presentation, then confirm scope and build order
Two things happen before any content is written: the visual approach gets
decided, and the plan gets confirmed.

**Choose the presentation from the source material** (unless the user
already dictated one in step 3). The signals noted in steps 4 and 6 point
at what the guide actually needs. Formulas want real typesetting (not
ASCII approximations), code wants monospace blocks with good/bad pairs,
diagram-only material wants figure slots with honest captions, MCQ exams
want hidden-answer question banks, essay exams want model outlines,
problem-solving exams want worked reasoning with each next step hidden.
Read `references/design_guidelines.md` for the full menu and the quality
bar (single file, offline-core, responsive, print-legible, accessible,
answers hidden until recall, consistent internal vocabulary). Those are
starting points, not a contract. The design should look like it was made
for this subject.

**Offer the recap layer.** A recap layer is a short reference pass over the
guide's key facts, meant to be read in about five minutes, with links back
into the full sections. Ask whether the user wants one and where: at the
top, for cramming, or at the end, as a review after learning. Recommend it
when the guide is long enough that revisiting it is hard, and ask without
pushing for short guides. Accept a no. Its form is the designer's choice,
like everything else in the guide.

**Then confirm with the user:** state the dependency-ordered build order
from step 5 (especially if it diverges from the course's own chapter
order), the presentation direction in one or two lines, and whether to
checkpoint after the first concept-group before continuing, or run
straight through. Default to checkpointing after the first chunk; show it
fully rendered and ask if the depth/style is right before repeating the
same approach across everything remaining.

### 8. Build incrementally, in dependency order
The guide's spine is the subject, not the exam. It opens on the subject's
central problem, with real content on screen before any exam mechanics.
Rubric mapping, format notes, and how-to-use material belong in a short
appendix at the end. Keep meta content near 10% of the guide; the source
and limits disclosure from step 10 counts toward that budget and should
stay tight.

Build following the dependency-ordered list from step 5, not the source's
chapter numbering. Append everything to a single growing HTML file. The
guide's chapters can still correspond to the course's actual chapters (so
navigation and the one-line cross-reference from step 5 stay useful), but
the *order* of chapters, and the order of sections *within* a chapter,
follows the dependency map, not the slide order. If a concept from
"chapter 6" had to move earlier because something in "chapter 2" depends
on it, write it where the dependency map puts it, and note the
cross-reference back to its real source chapter inline if that helps the
reader relate it back to their course.

For each concept:
- Lead with *why this concept matters / what problem it solves*, framed in
  terms of what the reader already knows from earlier in the guide. This
  is the actual payoff of dependency ordering: each new idea can lean on
  something the reader just built, instead of restating prerequisites.
- Anything with multiple similar variants (attack types, protocol modes,
  algorithm types) wants a side-by-side comparison, not sequential prose:
  a table where one fits, or whatever pattern the design defined.
- Anything sequential (handshakes, protocols, procedures) wants a visibly
  ordered step treatment.
- Add practice questions only where real exam or activity evidence
  supports them (step 6). Most sections need none, and a concept with one
  good question does not need a second copy in a bank. Every answer is
  hidden until the student attempts retrieval (the "testing effect" is the
  best-evidenced study technique there is, well ahead of re-reading or
  highlighting); `<details><summary>` is the zero-dependency default, or
  whatever mechanism the design chose. Never show question and answer
  both immediately visible; that's a worked example, not practice.
- Give every concept, definition, and example exactly one home. When one
  reappears later, use a single line and a link back, never a fresh
  explanation. No summary box that restates its own section, and no
  teaching the same definition three times (prose, then table, then
  answer). The recap layer is the one sanctioned exception, and only
  because it compresses and links instead of explaining.
- Explicitly call out common confusions where the exams show students
  predictably mix up two similar concepts, with a treatment distinct from
  ordinary prose.

Once the design's component vocabulary is set, reuse the same markup and
classes for the same kind of content across the whole guide. The design
may be invented, but drifting mid-build is not.

If the user asked for a recap layer, write it last, once every chapter
exists, so its facts match the guide and its links resolve. Build it from
the finished guide, not from the source digests or memory. Keep it to
compression: the guide's own facts in fewer words, never a second
explanation, never a new fact, and never a practice question. Every block
links back to the section that explains it. The recap is subject content,
not meta, so it does not count toward the meta budget. Insert it at the
agreed position and add its navigation entry in the same pass.

After the first chunk, pause and point the user at the file: save it where
they can open it (the working directory, or a path they name) and give
them the full path to open in a browser. Then continue, unless the user
already said to run straight through.

### 9. Validate before delivering
Run `scripts/check_html_guide.py <file>` on the final file. It checks the
silent failure modes that never raise an error on their own, plus the
mechanizable part of the Voice rules:

- Structure: tag balance, in-page links that resolve, duplicate ids,
  leftover placeholder markers (TODO/TBD/LOREM), accessibility basics
  (`<html lang>`, `<title>`, an `<h1>`, heading order, `<img alt>`), and
  network-dependent assets.
- Prose: dashes used as punctuation (error), duplicated or
  near-duplicated practice questions, and structural cadence signals
  (bold density, repeated sentence openings).
- Stock-phrase heuristics: the linter recognizes French and English
  phrase lists only. Other languages get the structural checks above, and
  rely on the self-review below for stock phrases.

Fix every `❌` before delivering. `⚠️` items are worth a look but won't
break rendering.

The script cannot judge content or design quality. Before delivering, do
three passes by hand:
- Read the prose. Any sentence you would not say out loud to a friend
  gets rewritten, not patched. Rewrite stock phrases in the guide's own
  language, using the Voice section's shapes as the reference.
- Acronym audit: list every acronym and course code, confirm each is
  expanded at first use in plain words (including the recap layer, when it
  opens the guide), and confirm no section title is a course code.
- Repetition audit: confirm each key concept has one home, that the recap
  layer only compresses and links, and that practice answers point back
  instead of re-teaching.

### 10. Deliver and disclose gaps honestly
Save the final file to the working directory (or the path the user named)
and tell them the exact path to open.

Explicitly flag what the extraction couldn't see: name the specific
flagged slides/chapters from step 4 (don't generalize away from the actual
list), and name any chapters built without matching exam evidence because
none was available. Also name any major topic that's central in the slides
but wasn't tested in any provided exam (from step 6); these are real exam
risk, not safe to leave implicit. Don't silently improvise without
disclosure. Separate what came from the provided materials, what was
verified with a search tool, and what was reconstructed from general
knowledge, concretely, not as a blanket disclaimer at the end.
