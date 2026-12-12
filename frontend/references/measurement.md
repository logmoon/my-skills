# Layout evidence

`scripts/check_page.py --measure` runs in the same Playwright pass as the
screenshot. It writes `page.measure.json` (or `page-<width>.measure.json` for
multiple widths) and, when there are flags, `page.annotated.png` (or
`page-<width>.annotated.png`). The JSON is evidence; the agent decides.

## Run

```sh
python <skill-dir>/scripts/check_page.py \
  --url http://127.0.0.1:5173 \
  --width 390 --width 768 --width 1440 \
  --screenshot /tmp/opencode/page.png \
  --measure
```

Read the printed `measurements` summary first, then the flagged JSON or the
annotated screenshot.

## What it contains

- `viewport`, `page`: viewport, scroll size, DPR, horizontal overflow.
- `elements[]`: visible text, interactive, painted, and layout elements with
  `id`, `tag`, `role`, `rect` in page CSS pixels, `parent`, and computed style
  (type, color, effective background, padding, gap, border, opacity).
- `palette[]`: text, background, and border colors with counts and example IDs.
- `type_scale[]`, `font_weights[]`.
- `spacing`: adjacent sibling gaps, repeated values, and padding values. The
  full gap list stays in the JSON; one-off gaps are not flagged.
- `alignment`: near-aligned sibling edge clusters.
- `flags[]`: ranked candidates with `confidence`, `element_ids`, `evidence`,
  and a short factual `message`.
- `summary`: counts by kind.

## Flags

- `near_duplicate_spacing`: two gap values within 1px both repeat.
- `near_duplicate_padding`: sibling elements of the same type in the same
  row/column use padding values within 2px on the same side.
- `near_duplicate_color`: two used colors within delta-E 3.
- `low_contrast`: text below WCAG AA for its size and weight, grouped by
  foreground/background pair.
- `alignment_offset`: sibling edges 1-3px apart in a group of three or more.
- `text_clipped`: hidden or clipped overflow on text.
- `text_overlap`: text boxes overlap.
- `small_touch_target`: interactive target under 24px at mobile width
  (WCAG 2.2 AA minimum).
- `horizontal_overflow`: the page scrolls sideways.

## How to use it

1. Read `summary` and the top flags. Do not dump the whole file into context.
2. Open the annotated screenshot. `F1` maps to `flags[0].id`.
3. Confirm the flag visually or in the DOM before changing code. A flag is a
   candidate, not a verdict.
4. Fix high-confidence, user-visible issues. Ignore low-confidence candidates
   that are intentional.
5. Re-run with `--measure` after the fix and compare.

## Limits

- Text over images, video, gradients, and opacity is marked unknown and
  skipped for contrast. Intentional truncation (`text-overflow: ellipsis`,
  line-clamp, or `max-height` plus hidden overflow) is not flagged as clipped.
- Shadow DOM and iframes are not measured.
- Static layout only: no hover, focus, disabled states, motion, or scrolling.
- Animations and transitions can shift rects; capture a settled state.
- Coordinates are page CSS pixels. Screenshots may be device pixels; the
  annotated image uses page coordinates.
