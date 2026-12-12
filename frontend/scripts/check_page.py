#!/usr/bin/env python3
"""Capture a page at several widths with console and network evidence.

Usage:
  python check_page.py --url http://127.0.0.1:5173
  python check_page.py --url http://127.0.0.1:5173 \
      --width 390 --width 768 --width 1440
  python check_page.py --url http://127.0.0.1:5173 --measure

The script prints JSON. It uses Chromium with --no-sandbox so it also works
inside a container or a bubblewrap sandbox. It does not click or submit
anything; script those flows separately.

The default screenshot path is under the OS temp directory. With --measure
it also writes, next to each screenshot:

  page.flags.json          all flags, selectors, and paths; read this first
  page.measure.json        full element evidence; drill-down only
  page.annotated.png       visual evidence when there are flags
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
MEASURE_JS = SCRIPT_DIR / "measure_page.js"
DEFAULT_SCREENSHOT = Path(tempfile.gettempdir()) / "opencode" / "page.png"

try:
    from playwright.sync_api import TimeoutError as PlaywrightTimeout
    from playwright.sync_api import sync_playwright
except ImportError:  # pragma: no cover - the message is the product
    print(
        "check_page.py: Playwright is not installed. "
        "Install it with `pip install playwright` and "
        "`playwright install chromium`, or use browser_view instead.",
        file=sys.stderr,
    )
    raise SystemExit(2)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Capture a page and report console/network problems.")
    parser.add_argument("--url", required=True, help="Page URL")
    parser.add_argument(
        "--width", type=int, action="append", default=None,
        help="Viewport width; repeat for multiple widths (default: 1280)")
    parser.add_argument("--height", type=int, default=900,
                        help="Viewport height (default: 900)")
    parser.add_argument(
        "--screenshot", default=str(DEFAULT_SCREENSHOT),
        help=f"Screenshot base path (default: {DEFAULT_SCREENSHOT})")
    parser.add_argument(
        "--wait", type=int, default=0,
        help="Extra milliseconds to wait after network idle")
    parser.add_argument(
        "--selector", default="",
        help="Optional selector whose text should be reported")
    parser.add_argument(
        "--timeout", type=float, default=30.0,
        help="Navigation timeout in seconds (default: 30)")
    parser.add_argument(
        "--full-page", action="store_true", default=True,
        help="Capture the full page (default)")
    parser.add_argument(
        "--viewport-only", dest="full_page", action="store_false",
        help="Capture only the viewport")
    parser.add_argument(
        "--measure", action="store_true",
        help="Write DOM layout evidence and an annotated screenshot")
    return parser.parse_args()


def _unique(items: list[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def main() -> int:
    args = _parse_args()
    widths = args.width or [1280]
    base = Path(args.screenshot).expanduser()
    base.parent.mkdir(parents=True, exist_ok=True)
    timeout_ms = max(1000, int(args.timeout * 1000))

    console: list[str] = []
    page_errors: list[str] = []
    measurement_errors: list[str] = []
    failed: list[str] = []
    screenshots: list[str] = []
    measurements: list[dict] = []
    final_url = ""
    title = ""
    selector_text = ""

    measure_js = ""
    if args.measure:
        try:
            measure_js = MEASURE_JS.read_text(encoding="utf-8")
        except OSError as error:
            print(
                f"check_page.py: cannot read {MEASURE_JS}: {error}",
                file=sys.stderr)
            return 2

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=True, args=["--no-sandbox"])
        try:
            for width in widths:
                page = browser.new_page(
                    viewport={"width": int(width), "height": int(args.height)})
                page.on(
                    "console",
                    lambda message: console.append(
                        f"{message.type}: {message.text}"))
                page.on("pageerror",
                        lambda error: page_errors.append(str(error)))
                page.on(
                    "requestfailed",
                    lambda request: failed.append(
                        f"{request.method} {request.url} "
                        f"{request.failure or 'failed'}"))
                try:
                    page.goto(args.url, wait_until="load",
                              timeout=timeout_ms)
                    try:
                        page.wait_for_load_state(
                            "networkidle", timeout=timeout_ms)
                    except PlaywrightTimeout:
                        console.append(
                            "warning: network did not go idle before timeout")
                    if args.wait:
                        page.wait_for_timeout(int(args.wait))
                    final_url = page.url
                    title = page.title()
                    if args.selector:
                        selector_text = page.locator(
                            args.selector).inner_text(timeout=timeout_ms)
                    suffix = f"-{width}" if len(widths) > 1 else ""
                    target = base.with_name(
                        f"{base.stem}{suffix}{base.suffix or '.png'}")
                    page.screenshot(path=str(target),
                                    full_page=bool(args.full_page))
                    screenshots.append(str(target))

                    if args.measure:
                        try:
                            page.evaluate(measure_js)
                            evidence = page.evaluate(
                                "(options) => window.__mySkillsMeasure(options)",
                                {"maxElements": 250})
                            if not isinstance(evidence, dict):
                                raise RuntimeError(
                                    "measure_page.js returned no evidence")
                            evidence["requested_width"] = width
                            evidence["screenshot"] = str(target)
                            evidence["annotated"] = None

                            if evidence.get("flags"):
                                try:
                                    page.evaluate(
                                        "(data) => window.__mySkillsAnnotate(data)",
                                        {"elements": evidence.get("elements", []),
                                         "flags": evidence.get("flags", [])})
                                    annotated = target.with_name(
                                        f"{target.stem}.annotated"
                                        f"{target.suffix or '.png'}")
                                    page.screenshot(
                                        path=str(annotated),
                                        full_page=bool(args.full_page))
                                    evidence["annotated"] = str(annotated)
                                except Exception as error:  # noqa: BLE001
                                    console.append(
                                        f"warning: annotation failed at "
                                        f"{width}px: {error}")
                                finally:
                                    try:
                                        page.evaluate(
                                            "() => window.__mySkillsClearAnnotation()")
                                    except Exception:  # noqa: BLE001
                                        pass

                            measure_path = target.with_name(
                                f"{target.stem}.measure.json")
                            measure_path.write_text(
                                json.dumps(
                                    evidence, indent=2, sort_keys=True),
                                encoding="utf-8")
                            flags_path = target.with_name(
                                f"{target.stem}.flags.json")
                            flags_doc = {
                                "schema": "my-skills/frontend/flags@1",
                                "url": evidence.get("url", page.url),
                                "title": evidence.get("title", title),
                                "width": width,
                                "viewport": evidence.get("viewport"),
                                "summary": evidence.get("summary", {}),
                                "flags": evidence.get("flags", []),
                                "files": {
                                    "measure": str(measure_path),
                                    "screenshot": str(target),
                                    "annotated": evidence.get("annotated"),
                                },
                            }
                            flags_path.write_text(
                                json.dumps(
                                    flags_doc, indent=2, sort_keys=True),
                                encoding="utf-8")
                            measurements.append({
                                "width": width,
                                "file": str(measure_path),
                                "flags_file": str(flags_path),
                                "annotated": evidence["annotated"],
                                "summary": evidence.get("summary", {}),
                                "flags": [
                                    {
                                        key: flag.get(key)
                                        for key in (
                                            "id",
                                            "kind",
                                            "confidence",
                                            "message",
                                            "selectors",
                                        )
                                    }
                                    for flag in evidence.get("flags", [])[:8]
                                ],
                            })
                        except Exception as error:  # noqa: BLE001
                            measurement_errors.append(
                                f"measurement failed at {width}px: {error}")
                except Exception as error:  # noqa: BLE001 - report, do not crash
                    page_errors.append(
                        f"{type(error).__name__} at {width}px: {error}")
                finally:
                    page.close()
        finally:
            browser.close()

    result = {
        "url": args.url,
        "final_url": final_url,
        "title": title,
        "widths": widths,
        "screenshots": screenshots,
        "console": _unique(console),
        "page_errors": _unique(page_errors),
        "measurement_errors": _unique(measurement_errors),
        "failed_requests": _unique(failed),
        "selector_text": selector_text,
    }
    if args.measure:
        result["measurements"] = measurements
    print(json.dumps(result, indent=2, sort_keys=True))
    ok = not page_errors and not failed and not measurement_errors
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
