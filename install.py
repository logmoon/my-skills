#!/usr/bin/env python3
"""Install selected skills into an agent skills directory.

Usage:
  python install.py list
  python install.py check
  python install.py install --all
  python install.py install --only frontend,code-review
  python install.py install --all --target claude --copy

Targets: opencode (default), claude, agents, or a directory path.
The default mode is a symlink on macOS/Linux and a copy on Windows.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HOME = Path.home()
TARGETS = {
    "opencode": HOME / ".config" / "opencode" / "skills",
    "claude": HOME / ".claude" / "skills",
    "agents": HOME / ".agents" / "skills",
}


def skill_dirs() -> list[Path]:
    return sorted(
        path for path in ROOT.iterdir()
        if path.is_dir() and (path / "SKILL.md").is_file()
    )


def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    data: dict[str, str] = {}
    for line in text[3:end].splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def section(text: str, title: str) -> str:
    match = re.search(rf"^## {re.escape(title)}\s*$", text, re.MULTILINE)
    if not match:
        return ""
    rest = text[match.end():]
    following = re.search(r"^##\s", rest, re.MULTILINE)
    return (rest[:following.start()] if following else rest).strip()


def validate() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    seen: dict[str, str] = {}

    for path in skill_dirs():
        text = (path / "SKILL.md").read_text(encoding="utf-8")
        meta = frontmatter(text)
        name = meta.get("name", "")
        description = meta.get("description", "")
        requirements = section(text, "Requirements")

        if not name:
            errors.append(f"{path.name}: missing `name` in frontmatter")
        elif name != path.name:
            errors.append(f"{path.name}: name is `{name}`, expected `{path.name}`")
        if not description:
            errors.append(f"{path.name}: missing `description` in frontmatter")
        if not requirements:
            errors.append(f"{path.name}: missing a non-empty `## Requirements` section")
        if name:
            if name in seen:
                errors.append(f"{path.name}: duplicate skill name `{name}`")
            seen[name] = path.name

        for ref in sorted(set(re.findall(r"`((?:scripts|references)/[^`]+)`", text))):
            if not (path / ref).exists():
                errors.append(f"{path.name}: referenced file not found: {ref}")

        lines = text.count("\n") + 1
        if lines > 350:
            warnings.append(f"{path.name}: {lines} lines (over 350; consider trimming)")

    return errors, warnings


def resolve_target(value: str) -> Path:
    if value in TARGETS:
        return TARGETS[value]
    path = Path(value).expanduser()
    return path if path.is_absolute() else (Path.cwd() / path).resolve()


def parse_selection(only: str | None, everything: bool) -> list[str]:
    names = [path.name for path in skill_dirs()]
    if everything:
        return names
    if not only:
        return []
    requested = [name for name in re.split(r"[,\s]+", only) if name]
    unknown = [name for name in requested if name not in names]
    if unknown:
        raise SystemExit(
            f"Unknown skill(s): {', '.join(unknown)}. "
            f"Available: {', '.join(names)}"
        )
    return list(dict.fromkeys(requested))


def remove_existing(dest: Path, force: bool, dry_run: bool) -> bool:
    if not dest.exists() and not dest.is_symlink():
        return True
    if not force:
        print(f"  skip (exists): {dest}")
        return False
    if dest.is_symlink() or dest.is_file():
        if not dry_run:
            dest.unlink()
        print(f"  replace: {dest}")
        return True
    backup = dest.with_name(f"{dest.name}.bak-{time.strftime('%Y%m%d-%H%M%S')}")
    if not dry_run:
        dest.rename(backup)
    print(f"  backup: {dest} -> {backup.name}")
    return True


def install_one(src: Path, dest: Path, mode: str, force: bool, dry_run: bool) -> None:
    if dest.is_symlink() and dest.resolve() == src.resolve():
        print(f"  ok (linked): {dest}")
        return
    if not remove_existing(dest, force, dry_run):
        return
    if dry_run:
        print(f"  would {mode}: {src} -> {dest}")
        return
    if mode == "copy":
        shutil.copytree(
            src, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
        )
        print(f"  copied: {dest}")
        return
    try:
        dest.symlink_to(src, target_is_directory=True)
        print(f"  linked: {dest}")
    except OSError as error:
        if os.name != "nt":
            raise
        print(f"  symlink failed ({error}); copying instead", file=sys.stderr)
        shutil.copytree(
            src, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
        )
        print(f"  copied: {dest}")


def prune_target(target: Path, keep: set[str], dry_run: bool) -> None:
    if not target.is_dir():
        return
    for entry in target.iterdir():
        if not entry.is_symlink():
            continue
        try:
            resolved = entry.resolve()
        except OSError:
            continue
        if resolved.parent != ROOT:
            continue
        if resolved.exists() and resolved.name in keep:
            continue
        if dry_run:
            print(f"  would prune: {entry}")
        else:
            entry.unlink()
            print(f"  pruned: {entry}")


def warn_config(target_name: str) -> None:
    if target_name != "opencode":
        return
    config = HOME / ".config" / "opencode" / "opencode.jsonc"
    if not config.is_file():
        config = HOME / ".config" / "opencode" / "opencode.json"
    if not config.is_file():
        return
    try:
        text = config.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return
    if str(ROOT) in text:
        print(
            "\nNote: opencode config still lists this repo in `skills.paths`.\n"
            "Remove that entry before using selected installs, or skills load twice."
        )


def cmd_list() -> int:
    for path in skill_dirs():
        text = (path / "SKILL.md").read_text(encoding="utf-8")
        meta = frontmatter(text)
        requirements = section(text, "Requirements")
        print(f"{meta.get('name', path.name)}")
        if meta.get("description"):
            print(f"  {meta['description']}")
        if requirements:
            for line in requirements.splitlines():
                print(f"  {line}")
        else:
            print("  ! missing ## Requirements")
        print()
    return 0


def cmd_check() -> int:
    errors, warnings = validate()
    for path in skill_dirs():
        print(f"✓ {path.name}")
    for warning in warnings:
        print(f"! {warning}")
    for error in errors:
        print(f"✗ {error}")
    return 1 if errors else 0


def cmd_install(args: argparse.Namespace) -> int:
    errors, warnings = validate()
    if errors:
        print("Cannot install; fix these first:", file=sys.stderr)
        for error in errors:
            print(f"  ✗ {error}", file=sys.stderr)
        return 1
    for warning in warnings:
        print(f"! {warning}")

    selected = parse_selection(args.only, args.all)
    if not selected and not args.prune:
        print("Choose --all, --only <names>, or --prune.", file=sys.stderr)
        return 2

    target = resolve_target(args.target)
    if not args.dry_run:
        target.mkdir(parents=True, exist_ok=True)

    if args.link and args.copy:
        print("Use --link or --copy, not both.", file=sys.stderr)
        return 2
    if args.copy:
        mode = "copy"
    elif args.link:
        mode = "link"
    else:
        mode = "copy" if os.name == "nt" else "link"

    print(f"Target: {target} ({mode})")
    for name in selected:
        install_one(ROOT / name, target / name, mode, args.force, args.dry_run)

    if args.prune:
        all_names = {path.name for path in skill_dirs()}
        prune_target(target, set(selected) or all_names, args.dry_run)

    if not args.dry_run:
        warn_config(args.target)
    print("\nDone. Restart or reload your agent if the skills do not appear.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install and validate agent skills."
    )
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="list skills and requirements")
    sub.add_parser("check", help="validate skill layout and requirements")

    install = sub.add_parser("install", help="install selected skills")
    install.add_argument("--all", action="store_true", help="install every skill")
    install.add_argument("--only", help="comma-separated skill names")
    install.add_argument(
        "--target", default="opencode",
        help="opencode, claude, agents, or a directory path",
    )
    install.add_argument("--copy", action="store_true", help="copy instead of link")
    install.add_argument("--link", action="store_true", help="link instead of copy")
    install.add_argument("--force", action="store_true", help="replace existing skills")
    install.add_argument("--prune", action="store_true", help="remove stale links")
    install.add_argument("--dry-run", action="store_true", help="show changes only")

    args = parser.parse_args()
    if args.command == "list":
        return cmd_list()
    if args.command == "check":
        return cmd_check()
    if args.all and args.only:
        print("Use --all or --only, not both.", file=sys.stderr)
        return 2
    return cmd_install(args)


if __name__ == "__main__":
    raise SystemExit(main())
