# AI tells and plain-language repairs

These are patterns that make prose sound generated. A single one is not a
crime. A cluster of them is the tell.

## Shapes to remove
- **Antithesis as a punchline:** "It's not X, it's Y." State Y.
- **Not only X, but Y:** usually two sentences pretending to be one.
- **Postponed negation:** "You measure relevance, not numbers." Say what you
  measure.
- **Cleft openers:** "What matters is," "What you need to understand is."
  Start with the thing.
- **Meta-summary:** "In short," "Put another way," "The key takeaway." If the
  point was clear, the label is noise.
- **Rhetorical setup:** "Imagine," "What if," "Think about it." Start with
  the situation.
- **Rule of three:** three adjectives or three parallel clauses where one
  idea was meant. Cut two.
- **False range:** "from X to Y" when X and Y are not on one scale.
- **Explaining the obvious:** a sentence that defines a term the reader
  already knows.
- **Closing bow:** "Hope this helps," "Let me know if you have questions."
  End on the last useful sentence.

## Words to question
These are not banned, but they often hide a vague claim:
- seamless, robust, powerful, scalable, innovative, cutting-edge;
- leverage, utilize, facilitate, optimize, streamline;
- delve, dive into, unpack, explore;
- landscape, ecosystem, tapestry, journey;
- revolutionary, game-changing, best-in-class;
- simply, just, easily, obviously.

Replace the word with the concrete thing it was standing in for. "Robust"
usually means "handles the three failures we tested." Say that.

## Punctuation
- Prefer commas, colons, parentheses, or a new sentence over an em dash. If
  the house style uses em dashes, or you are quoting a source, follow it; do
  not make it the default rhythm.
- Hyphens inside compound words are fine.
- Do not use a semicolon to hold two unrelated sentences together.
- Do not use scare quotes around a normal word.

## Structure
- Do not open every paragraph with a bold label.
- Do not put every idea in a bullet list. Prose is for reasoning; lists are
  for parallel items.
- Do not use a heading for a single sentence.
- Do not repeat the heading in the first line.
- Do not summarize at the end what the reader just read.
- Do not write three examples when one proves the point.

## Tone
- Do not apologize for the document.
- Do not flatter the reader.
- Do not perform enthusiasm.
- Do not hedge a decision you actually made.
- Do not blame the user for an error.
- Do not write "we" when you mean the system or the reader.

## Before and after
Before:
> In today's fast-paced development landscape, it's important to note that
> robust error handling is not just a nice-to-have, it's essential. Let's dive
> into how we can leverage best practices to seamlessly streamline this.

After:
> Every request can fail. Catch the failure at the boundary, return a stable
> error, and log the request id. The retry path is tested separately.

Before:
> The implementation utilizes a caching layer to facilitate optimal
> performance across the application.

After:
> The search results are cached for 60 seconds. A write invalidates the cache.

Before:
> This powerful feature seamlessly integrates with your existing workflow.

After:
> The command reads the existing config and writes one new key. It does not
> change the other values.

## Final check
- Read it aloud. Does it sound like a person explaining something?
- Can you point to the fact behind every adjective?
- Did you remove one sentence per paragraph?
- Does the first sentence carry information?
- Does the last sentence do work?
