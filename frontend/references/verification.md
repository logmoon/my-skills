# Browser verification

A UI change is not verified by the build alone. The build proves the code
compiles. It does not prove the page renders, the console is clean, the
layout survives a phone, or the primary path works.

## 1. Use the project's own commands
Find the commands in the README or manifest. Typical examples:
- JavaScript/TypeScript: the project's package manager (`pnpm`, `npm`,
  `yarn`, or `bun`) run `check`, `build`, and `test`.
- Python: `pytest`, `ruff check`, `mypy`.
- Go: `go test ./...`, `go vet ./...`.
- Rust: `cargo test`, `cargo clippy`.

Run the check and build before the browser. A clean build narrows the
problem. It does not replace the browser.

## 2. Start the app
Use the project's dev or preview command. Wait until the port is serving
before opening a browser. Do not test the production URL if the change is in
the dev branch.

## 3. Capture evidence
Use the skill's `scripts/check_page.py` when Playwright is available:

```sh
python <skill-dir>/scripts/check_page.py \
  --url http://127.0.0.1:5173 \
  --width 390 --width 768 --width 1440
```

Resolve `<skill-dir>` from the skill's support files; the `skill_view` header
lists them. Use an interpreter that has Playwright: the project's virtualenv,
or `uv run --with playwright python ...`. Install the browser once with
`playwright install chromium` if it is missing.

The script prints JSON with the final URL, title, screenshot paths, console
errors, page errors, and failed requests. It uses Chromium with
`--no-sandbox` so it works inside a container or sandbox. Use it for local or
trusted pages; the outer sandbox is the boundary. Exit code 1 means a page
error or a failed request; console errors are reported as evidence, not an
automatic failure.

Add `--measure` for visual changes. It writes `page.flags.json` (all flags,
selectors, and paths), `page.measure.json` (full element evidence), and an
annotated screenshot next to each capture. Read the flags file first; use the
measure file only to drill into a specific element. The schema and flag
meanings are in `measurement.md`. The default screenshot path is under the OS
temp directory; pass `--screenshot` to choose another.

If Playwright is not available, use your agent's browser tool in snapshot or
screenshot mode. A snapshot includes visible text, links, console errors, and
failed requests. A snapshot cannot click, so use it for rendering checks and
script the interaction separately. If the tool cannot reach localhost, run the
check from a separate session or open a public preview.

## 4. Check three widths
- 390px: phone. Check overflow, fixed bars, touch targets, and stacked
  layout.
- 768px: tablet. Check the in-between state, not just phone and desktop.
- 1440px: desktop. Check content width, whitespace, and multi-column
  alignment.

At each width:
- no horizontal scroll;
- no clipped or overlapping text;
- the primary action is visible and reachable;
- the layout order is sensible;
- the page still looks like the same product.

## 5. Check the console and network
- No uncaught errors.
- No failed requests for assets, fonts, or API calls.
- No warnings that indicate a real problem, such as hydration mismatches,
  missing keys, or deprecated APIs.
- No secrets or tokens in logs.
- No request loop or duplicate fetch storm.

## 6. Walk the primary path
Use a script or the browser:
- land on the entry point;
- complete the main action;
- confirm the success state;
- trigger the error state;
- recover;
- go back;
- repeat by keyboard.

If the page has a form, submit it empty, with invalid data, and with valid
data. If it has a list, check empty, one item, many items, and a long label.
If it has a destructive action, check the confirmation and the cancel path.

## 7. Look at the screenshots
A screenshot is evidence, not decoration. Check:
- hierarchy at a glance;
- alignment and spacing rhythm;
- density and balance;
- contrast and focus;
- overflow and clipping;
- whether the screen belongs to the same product as its siblings.

If you ran with `--measure`, read `*.flags.json` and the annotated
screenshot. Use the selectors to locate elements. Treat flags as candidates:
confirm them visually or in the DOM before changing code. Do not accept "it
looks fine" without looking. Do not accept a screenshot as proof of a click
path.

## 8. Definition of done
- Check and build pass.
- The app runs.
- Console and network are clean.
- Three widths render correctly.
- The primary path works by mouse and keyboard.
- The empty, loading, error, and success states are covered.
- The screenshot review found no unexplained drift.
- Measurement flags were triaged, not ignored or blindly applied.

If a check cannot be run, say which one and why. Do not claim it passed.
