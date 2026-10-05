#!/usr/bin/env python3
"""
Validate an HTML revision guide built by this skill. The guide's design is
chosen per guide (see references/design_guidelines.md), so this script
checks only rules that hold for any good guide, never a fixed component
vocabulary:

1. Tag balance: structural tags that must be explicitly closed (div,
   section, table, ul, h1-h6, ...) left unclosed or mismatched. Easy to
   introduce when writing many similar content boxes back to back, and
   browsers render past it instead of raising anything.
2. In-page links: an href="#id" with no matching id silently does nothing
   (broken nav/TOC), and duplicate ids make links land in the wrong place.
3. Leftover placeholders: TODO/TBD/LOREM-style markers left in delivered
   prose, plus a heuristic glance at bracketed tokens.
4. Prose style (see the Voice section in SKILL.md). Dashes used as
   punctuation are errors. Stock-phrase detection recognizes French and
   English phrase lists only; the structural cadence checks (bold density,
   repeated sentence openings) work in any language.
5. Practice-question hygiene: identical question summaries are errors,
   near-duplicates are warnings.
6. Basic accessibility: non-empty <html lang>, <title>, an <h1>, heading
   levels that don't skip, and alt attributes on images.
7. Network-dependent assets: allowed, but reported, since the guide should
   still work offline.

It intentionally does NOT check content quality (is this exam answer
correct?) or design quality (contrast, mobile behavior, consistency across
chapters). Those need eyes, per references/design_guidelines.md.

Usage: python3 check_html_guide.py path/to/guide.html
"""
import difflib
import re
import sys
from html.parser import HTMLParser

from bs4 import BeautifulSoup

# Structural tags that must be explicitly closed and are common in guides.
# Deliberately excludes elements whose end tag is optional in HTML (p, li,
# td, tr, dt, dd, option, ...). Flagging those would produce false
# positives, since omitting their end tags is valid HTML. Inline formatting
# tags (span, a, strong, em, ...) are excluded too: an unclosed one rarely
# breaks layout the way an unclosed <div> does.
EXPLICIT_CLOSE_TAGS = {
    "html", "head", "body", "div", "section", "article", "aside", "main",
    "nav", "header", "footer", "figure", "figcaption", "table", "ul", "ol",
    "details", "blockquote", "pre", "form", "video", "audio", "canvas",
    "template", "h1", "h2", "h3", "h4", "h5", "h6",
}

# Marker words that shouldn't survive into a delivered guide. ERROR markers
# have no legitimate course-material use; PLACEHOLDER is only a warning,
# since a course on HTML/CSS or linguistics can legitimately discuss the
# word itself.
PLACEHOLDER_MARKERS = [
    (re.compile(r"\bTODO\b", re.I), "TODO", "error"),
    (re.compile(r"\bTBD\b", re.I), "TBD", "error"),
    (re.compile(r"\bFIXME\b", re.I), "FIXME", "error"),
    (re.compile(r"\bLOREM\s+IPSUM\b", re.I), "LOREM IPSUM", "error"),
    (re.compile(r"\bPLACEHOLDER\b", re.I), "PLACEHOLDER", "warning"),
]

# Heuristic: bracketed tokens like "[Subject]" smell like unfinished template
# text, but legitimate math ([a, b]) and citations ([Smith 2020]) match too,
# so results are only warnings.
BRACKET_TOKEN = re.compile(r"\[[A-Za-z][^\[\]]{2,40}\]")

# Style rules from SKILL.md's Voice section. The shapes are universal; the
# phrase lists recognize French and English only, so they are one heuristic
# among several, never the whole enforcement.
#
# Dashes: em-dash anywhere in prose, en-dash when spaced, and markdown-style
# " -- ". Unspaced en-dashes in numeric ranges (1972-2026) are left alone.
DASH_PATTERN = re.compile(r"\u2014|\s\u2013\s|\s--\s")

BANNED_CONSTRUCTIONS = [
    (re.compile(r"ce n'est pas[^.!?]{0,80}?,\s*c'est", re.I),
     'antithesis "ce n\'est pas X, c\'est Y"'),
    (re.compile(r"il ne s'agit pas[^.!?]{0,80}?\bmais\b", re.I),
     'antithesis "il ne s\'agit pas de X mais de Y"'),
    (re.compile(r"\b(?:pas|non) seulement\b", re.I),
     '"pas seulement X, mais Y"'),
    (re.compile(r"\bc'est (?:là|exactement|précisément) (?:que|ce)\b", re.I),
     '"c\'est là que / c\'est exactement ce que"'),
    (re.compile(r"\b(?:en clair|autrement dit|en résumé|pour résumer)\b", re.I),
     'meta-summary label ("En clair", "Autrement dit", ...)'),
    (re.compile(r"\bà retenir\b", re.I),
     'meta-summary label ("À retenir")'),
    (re.compile(r"\bit(?:'s| is) not (?:just|only)\b", re.I),
     'antithesis "It\'s not just X, it\'s Y"'),
    (re.compile(r"\bnot just\b", re.I),
     '"not just X, but Y"'),
]

FUZZY_STYLE_WARNINGS = [
    (re.compile(r",\s*pas (?:un|une|le|la|les|des|du)\b", re.I),
     'postponed negation ("..., pas des chiffres")'),
    (re.compile(r"\bimaginez\b|\bpensez-y\b", re.I),
     '"imaginez / pensez-y"'),
    (re.compile(r"\bet si [^?]{0,60}\?", re.I),
     'rhetorical "Et si ... ?"'),
    (re.compile(r"\b(?:à noter|l'essentiel)\b", re.I),
     'meta-summary label ("À noter", "L\'essentiel")'),
    (re.compile(r"\bnot only\b", re.I),
     '"not only ... but ..."'),
]

# Cadence heuristics that need no word list, so they apply in any language.
BOLD_DENSITY_WARNING = 1.5  # bold runs per paragraph
OPENING_REPEAT_MIN = 3      # identical sentence openings before warning
PROSE_EXCLUDE_PARENTS = ["pre", "code", "script", "style"]
VOICE_EXCLUDE_PARENTS = PROSE_EXCLUDE_PARENTS + ["blockquote", "q", "cite"]


class TagBalanceChecker(HTMLParser):
    """Stack-based check for unclosed or mismatched structural tags.

    HTMLParser already knows how to skip HTML comments and treat <script>/
    <style> content as raw text, so those can't masquerade as real tags
    here."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []  # (tag, line)
        self.issues = []

    def _line(self):
        return self.getpos()[0]

    def handle_starttag(self, tag, attrs):
        if tag in EXPLICIT_CLOSE_TAGS:
            self.stack.append((tag, self._line()))

    def handle_startendtag(self, tag, attrs):
        # XHTML-style self-closing structural tags (<div/>) contribute
        # nothing to track.
        pass

    def handle_endtag(self, tag):
        if tag not in EXPLICIT_CLOSE_TAGS:
            return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for unclosed_tag, unclosed_line in self.stack[i + 1:]:
                    self.issues.append(
                        f"Line {unclosed_line}: <{unclosed_tag}> is never closed "
                        f"(</{tag}> on line {self._line()} arrives first)"
                    )
                del self.stack[i:]
                return
        self.issues.append(
            f"Line {self._line()}: stray </{tag}> with no matching open tag"
        )

    def report_unclosed(self):
        for tag, line in self.stack:
            self.issues.append(
                f"Line {line}: <{tag}> is never closed (reached end of file)"
            )
        return self.issues


def _visible_text(soup, excluded_parents):
    root = soup.body or soup
    chunks = []
    for node in root.find_all(string=True):
        if node.find_parent(excluded_parents):
            continue
        chunks.append(str(node))
    return " ".join(chunks)


def prose_text(soup):
    """Visible guide text for placeholder scanning, with code samples
    excluded: a TODO inside a code example is legitimate teaching material,
    not an unfinished placeholder."""
    return _visible_text(soup, PROSE_EXCLUDE_PARENTS)


def voice_text(soup):
    """The guide's own prose for style checks. Verbatim quotes
    (blockquote/q/cite) are excluded along with code, since a source quote
    keeps its own punctuation and phrasing."""
    return _visible_text(soup, VOICE_EXCLUDE_PARENTS)


def _snippet(text, match, width=30):
    return " ".join(text[max(0, match.start() - width):match.end() + width].split())


def check_placeholders(text):
    errors, warnings = [], []
    for pattern, name, severity in PLACEHOLDER_MARKERS:
        if pattern.search(text):
            message = (
                f'"{name}" marker left in the guide text, replace it with '
                f"real content before delivering"
            )
            (errors if severity == "error" else warnings).append(message)
    bracket_tokens = sorted(set(BRACKET_TOKEN.findall(text)))
    if bracket_tokens:
        shown = ", ".join(bracket_tokens[:8])
        if len(bracket_tokens) > 8:
            shown += f" (+{len(bracket_tokens) - 8} more)"
        warnings.append(
            f"bracketed tokens that could be unfinished placeholders (or "
            f"legitimate citations/math, give them a glance): {shown}"
        )
    return errors, warnings


def check_prose_style(text):
    """Dashes and phrase lists. The phrase lists are FR/EN heuristics; the
    Voice section itself is the rule, applied by the self-review in the
    guide's own language."""
    errors, warnings = [], []
    dash_hits = list(DASH_PATTERN.finditer(text))
    if dash_hits:
        examples = "; ".join(_snippet(text, m) for m in dash_hits[:3])
        errors.append(
            f"{len(dash_hits)} dash(es) used as punctuation. The Voice "
            f"section bans them; use commas, colons, parentheses, or a new "
            f"sentence. Examples: {examples}"
        )
    for pattern, label in BANNED_CONSTRUCTIONS:
        matches = list(pattern.finditer(text))
        if matches:
            errors.append(
                f"banned construction, {label}: {len(matches)} occurrence(s). "
                f'First: "{_snippet(text, matches[0], 20)}"'
            )
    for pattern, label in FUZZY_STYLE_WARNINGS:
        matches = list(pattern.finditer(text))
        if matches:
            warnings.append(
                f"possible stock phrase, {label}: {len(matches)} "
                f'occurrence(s). First: "{_snippet(text, matches[0], 20)}"'
            )
    return errors, warnings


def _sentence_units(text):
    units = re.split(r"(?<=[.!?])\s+|(?<=[。？！])", text)
    return [u.strip() for u in units if len(u.strip()) > 15]


def _opening(unit, words=3, fallback_chars=12):
    tokens = unit.split()
    if len(tokens) >= words:
        return " ".join(tokens[:words]).lower()
    return unit[:fallback_chars].lower()


def check_cadence(soup, text):
    """Language-agnostic signals of machine rhythm: every paragraph opening
    with a bold label, and the same sentence opening repeated everywhere."""
    warnings = []
    paragraphs = soup.select("p")
    if paragraphs:
        bold_runs = len(soup.select("strong, b"))
        if bold_runs / len(paragraphs) > BOLD_DENSITY_WARNING:
            warnings.append(
                f"{bold_runs} bold runs for {len(paragraphs)} paragraphs. "
                f"Bold should mark a term being defined, not open most "
                f"paragraphs."
            )
    counts = {}
    for unit in _sentence_units(text):
        opening = _opening(unit)
        counts[opening] = counts.get(opening, 0) + 1
    repeated = sorted(
        ((count, opening) for opening, count in counts.items()
         if count >= OPENING_REPEAT_MIN),
        reverse=True,
    )
    for count, opening in repeated[:5]:
        warnings.append(
            f'{count} sentences start with "{opening}". Vary the openings.'
        )
    return warnings


def check_duplicate_questions(soup):
    """Identical question summaries are errors; near-duplicates are
    warnings. Similarity uses difflib rather than word tokenization so it
    behaves in languages without spaces. Only <details><summary> pairs are
    inspected, the zero-dependency question shape the skill recommends;
    custom question markup gets no coverage here, an accepted limit."""
    errors, warnings = [], []
    questions = []
    for summary in soup.select("details summary"):
        text = " ".join(summary.get_text(" ", strip=True).split())
        if text:
            questions.append(text)

    counts = {}
    first_seen = {}
    for question in questions:
        key = question.casefold()
        counts[key] = counts.get(key, 0) + 1
        first_seen.setdefault(key, question)
    for key, count in counts.items():
        if count > 1:
            errors.append(
                f'identical question appears {count} times: '
                f'"{first_seen[key][:80]}"'
            )

    unique = list(first_seen.values())
    for i in range(len(unique)):
        for j in range(i + 1, len(unique)):
            # Short questions share too much boilerplate ("Qu'est-ce que
            # X ?"), so similarity is only meaningful once both are long
            # enough to carry real content.
            if min(len(unique[i]), len(unique[j])) < 40:
                continue
            ratio = difflib.SequenceMatcher(
                None, unique[i].casefold(), unique[j].casefold()
            ).ratio()
            if ratio > 0.75:
                warnings.append(
                    f"near-duplicate questions ({ratio:.0%} similar): "
                    f'"{unique[i][:60]}" / "{unique[j][:60]}"'
                )
    return errors, warnings


def check_links(soup):
    errors, warnings = [], []
    id_counts = {}
    for el in soup.select("[id]"):
        id_counts[el["id"]] = id_counts.get(el["id"], 0) + 1
    for id_, count in id_counts.items():
        if count > 1:
            errors.append(
                f'duplicate id="{id_}" appears {count} times; in-page links '
                f"to it land on the first occurrence"
            )

    for anchor in soup.select('a[href^="#"]'):
        href = anchor.get("href", "")
        label = " ".join(anchor.get_text(strip=True).split())[:40] or "(no text)"
        if href == "#":
            warnings.append(
                f'anchor "{label}" uses href="#", a placeholder link; give '
                f"it a real target or remove it"
            )
        elif href[1:] not in id_counts:
            errors.append(
                f'anchor "{label}" links to "{href}" but no element has '
                f'id="{href[1:]}"; this link silently does nothing'
            )
    return errors, warnings


def check_accessibility(soup):
    errors, warnings = [], []
    html_tag = soup.find("html")
    if not html_tag or not (html_tag.get("lang") or "").strip():
        errors.append(
            'missing non-empty <html lang="...">: browsers, screen readers, '
            f"and translation rely on it"
        )
    title = soup.find("title")
    if not title or not title.get_text(strip=True):
        errors.append("<title> is missing or empty")

    if not soup.find("h1"):
        warnings.append("no <h1> anywhere, the guide has no top-level title")

    prev_level = 0
    for heading in soup.select("h1, h2, h3, h4, h5, h6"):
        level = int(heading.name[1])
        if prev_level and level > prev_level + 1:
            label = " ".join(heading.get_text(strip=True).split())[:50]
            warnings.append(
                f'heading level jumps h{prev_level} -> h{level} at "{label}"; '
                f"a skipped level breaks the document outline"
            )
        prev_level = level

    for img in soup.select("img"):
        if img.get("alt") is None:
            src = (img.get("src") or "?")[:60]
            errors.append(
                f'<img src="{src}"> has no alt attribute, add alt text '
                f'(alt="" if purely decorative)'
            )
    return errors, warnings


def check_network_assets(soup, html):
    urls = []
    for tag, attr in (("link", "href"), ("script", "src"), ("iframe", "src")):
        for el in soup.select(f"{tag}[{attr}]"):
            url = (el.get(attr) or "").strip()
            if url.startswith(("http://", "https://", "//")):
                urls.append(url)
    for ref in re.findall(
        r"""(?:url\(\s*['"]?|@import\s+['"])((?:https?:)?//[^)'"\s]+)""", html
    ):
        urls.append(ref)
    urls = list(dict.fromkeys(urls))
    if not urls:
        return []
    shown = ", ".join(urls[:6])
    if len(urls) > 6:
        shown += f" (+{len(urls) - 6} more)"
    return [
        f"network-dependent asset(s): {shown}. These are allowed, but the "
        f"guide must still degrade gracefully offline (system-font "
        f"fallbacks, fallback math rendering, etc.)"
    ]


def _plural(count, singular):
    return f"{count} {singular}" if count == 1 else f"{count} {singular}s"


def structure_summary(soup):
    return (
        f"{_plural(len(soup.select('h1, h2, h3, h4, h5, h6')), 'heading')}, "
        f"{_plural(len(soup.select('table')), 'table')}, "
        f"{_plural(len(soup.select('details')), 'hidden-answer block')}, "
        f"{_plural(len(soup.select('img')), 'image')}, "
        f"{len(soup.select('strong, b'))} bold run(s)"
    )


def flush(errors, warnings, ok_message):
    for e in errors:
        print(f"❌ {e}")
    for w in warnings:
        print(f"⚠️  {w}")
    if not errors and not warnings:
        print(f"✅ {ok_message}")
    return not errors


def main(path):
    try:
        with open(path, encoding="utf-8") as f:
            html = f.read()
    except FileNotFoundError:
        print(f"❌ File not found: {path}")
        return False

    all_ok = True

    balance = TagBalanceChecker()
    balance.feed(html)
    balance.close()
    issues = balance.report_unclosed()
    if issues:
        all_ok = False
        print(f"❌ Tag balance: {len(issues)} issue(s)")
        for issue in issues:
            print(f"   {issue}")
    else:
        print("✅ Tag balance OK: no unclosed or mismatched structural tags")

    soup = BeautifulSoup(html, "html.parser")
    prose = prose_text(soup)
    voice = voice_text(soup)

    if not flush(
        *check_placeholders(prose),
        "No leftover placeholder markers found",
    ):
        all_ok = False

    if not flush(
        *check_prose_style(voice),
        "Prose style OK: no banned punctuation or stock constructions",
    ):
        all_ok = False

    flush(
        [],
        check_cadence(soup, voice),
        "Cadence OK: no bold-label or sentence-opening monotony",
    )

    if not flush(
        *check_duplicate_questions(soup),
        "Practice questions OK: no duplicates",
    ):
        all_ok = False

    if not flush(
        *check_links(soup),
        "Links OK: every in-page link resolves and no id is duplicated",
    ):
        all_ok = False

    if not flush(
        *check_accessibility(soup),
        "Accessibility basics OK: lang, title, h1, heading order, img alt",
    ):
        all_ok = False

    # Network assets are warnings only: a CDN dependency doesn't fail the
    # guide, it just needs graceful offline degradation.
    flush([], check_network_assets(soup, html),
          "No network-dependent assets, fully self-contained")

    print(f"ℹ️  Structure: {structure_summary(soup)}")

    print()
    if all_ok:
        print(f"PASS: {path}")
    else:
        print(
            f"FAIL: {path}. Fix the ❌ items above before delivering. "
            f"⚠️ items are worth a look but won't break the page."
        )

    return all_ok


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 check_html_guide.py path/to/guide.html")
        sys.exit(1)
    sys.exit(0 if main(sys.argv[1]) else 1)
