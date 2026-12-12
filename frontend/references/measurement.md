# Layout evidence

`scripts/check_page.py --measure` runs in the same Playwright pass as the
screenshot. It writes `page.flags.json`, `page.measure.json`, and, when there
are flags, `page.annotated.png` (with `-<width>` in the name for multiple
widths). The JSON is evidence; the agent decides.

## Run

```sh
python <skill-dir>/scripts/check_page.py \
  --url http://127.0.0.1:5173 \
  --width 390 --width 768 --width 1440 \
  --measure
```

The default screenshot path is under the OS temp directory; pass
`--screenshot` to choose another.

## Files

- `page.flags.json`: summary, all flags, selectors, and paths. Read this first.
- `page.measure.json`: every measured element. Drill down by ID; do not paste
  the whole file into context.
- `page.annotated.png`: visual evidence. `F1` maps to `flags[0]`.

The printed `measurements` summary also lists the top flags and all three
paths.

## What it contains

- `viewport`, `page`: viewport, scroll size, DPR, horizontal overflow.
- `elements[]`: visible text, interactive, painted, and layout elements with
  `id`, `tag`, `role`, `selector`, `snippet`, `rect` in page CSS pixels,
  `parent`, and computed style (type, color, effective background, padding,
  gap, border, opacity).
- `palette[]`: text, background, and border colors with counts and example IDs.
- `type_scale[]`, `font_weights[]`.
- `spacing`: adjacent sibling gaps, repeated values, and padding values. The
  full gap list stays in the JSON; one-off gaps are not flagged.
- `alignment`: near-aligned sibling edge clusters.
- `flags[]`: ranked candidates with `confidence`, `element_ids`, `selectors`,
  the first element's `snippet`, `evidence`, and a short factual `message`.
- `summary`: counts by kind.

## Flags

- `near_duplicate_spacing`: two gap values within 1px both repeat.
- `near_duplicate_padding`: sibling elements of the same type in the same
  row/column use padding values within 2px on the same side.
- `near_duplicate_color`: two used colors within delta-E 3.
- `low_contrast`: text below WCAG AA for its size and weight, grouped by
  foreground/background pair.
- `alignment_offset`: same-type, like-sized sibling edges 1-3px apart in a
  group of three or more.
- `text_clipped`: hidden or clipped overflow on text.
- `small_touch_target`: interactive target under 24px at mobile width
  (WCAG 2.2 AA minimum).
- `horizontal_overflow`: the page scrolls sideways.

## How to use it

1. Read `page.flags.json`, not the full `page.measure.json`.
2. Use a flag's `selectors` to locate the element; `snippet` shows its start
   tag and classes.
3. Open the annotated screenshot. `F1` maps to `flags[0].id`.
4. Confirm the flag visually or in the DOM before changing code. A flag is a
   candidate, not a verdict.
5. Fix high-confidence, user-visible issues. Ignore low-confidence candidates
   that are intentional.
6. Re-run with `--measure` after the fix and compare.

## Limits

- Text over images, video, gradients, and opacity is marked unknown and
  skipped for contrast. Near-identical white-on-white or black-on-black pairs
  are also skipped as likely missed backdrops. Intentional truncation
  (`text-overflow: ellipsis`, line-clamp, `max-height` plus hidden overflow,
  or a wide marquee) is not flagged as clipped.
- Shadow DOM and iframes are not measured.
- If measurement fails while the page still renders, the error is reported in
  `measurement_errors`, separate from `page_errors`.
- Static layout only: no hover, focus, disabled states, motion, or scrolling.
- Text overlap is not flagged: static boxes mislead with floats, transforms,
  and stacked layouts. Check it visually.
- Animations and transitions can shift rects; capture a settled state.
- Coordinates are page CSS pixels. Screenshots may be device pixels; the
  annotated image uses page coordinates.
