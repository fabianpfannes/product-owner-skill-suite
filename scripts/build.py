#!/usr/bin/env python3
"""Build the Product Owner Skill Suite plugin: one file for the Claude app and Claude Code.

Usage:
    python scripts/build.py                          # dist/product-owner-skill-suite.plugin
    python scripts/build.py --settings my-team.md    # the same, with your team's settings inside
    python scripts/build.py --sync                   # only copy the shared files into the skills

Steps:
  1. copy shared/*.md into every skill's references/ folder, because a skill in
     the Claude app can only count on the files in its own folder. Edit the files
     in shared/, never the copies; commit both,
  2. validate the source,
  3. zip plugin/ to dist/product-owner-skill-suite.plugin. With --settings, the filled
     settings travel along as the skill product-owner-skill-suite-settings.

A .plugin file is a ZIP archive.
"""
import argparse
import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate  # noqa: E402  (sibling module)

REPO, PLUGIN, SHARED = validate.REPO, validate.PLUGIN, validate.SHARED
FIXED_DATE = (2026, 1, 1, 0, 0, 0)  # reproducible archives


def sync():
    """Copy the shared files into every skill. Returns the files that changed."""
    changed = []
    for skill in validate.skill_dirs():
        refs = skill / "references"
        refs.mkdir(exist_ok=True)
        for source in sorted(SHARED.glob("*.md")):
            target = refs / source.name
            text = validate.shared_copy(source)
            if not target.is_file() or target.read_text(encoding="utf-8") != text:
                target.write_text(text, encoding="utf-8")
                changed.append(target.relative_to(REPO).as_posix())
    return changed


def settings_skill(path):
    """Turn a filled copy of shared/settings-template.md into the skill product-owner-skill-suite-settings."""
    text = re.sub(r"<!--.*?-->", "", path.read_text(encoding="utf-8"), flags=re.S).strip()
    left = [m for m in re.findall(r"\{\{[^}]*\}\}", text) if m != "{{discover}}"]
    if left:
        sys.exit(f"{path}: not filled in yet: {', '.join(left[:5])}")
    first_run = (SHARED / "first-run.md").read_text(encoding="utf-8")
    front = re.search(r"^---\nname: product-owner-skill-suite-settings\n.*?\n---\n", first_run, re.S | re.M).group(0)
    return front + "\n" + text.replace("{{discover}}", "discover") + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--settings", type=Path, help="your team's filled settings file")
    ap.add_argument("--out", type=Path, default=REPO / "dist", help="output folder (default: dist/)")
    ap.add_argument("--sync", action="store_true", help="only copy the shared files into the skills")
    args = ap.parse_args()

    for name in sync():
        print(f"updated  {name}")
    errors = validate.validate_source()
    if errors:
        print("\n".join(f"ERROR {e}" for e in errors))
        return 1
    if args.sync:
        return 0
    if args.settings and not args.settings.is_file():
        sys.exit(f"Settings file not found: {args.settings}")

    files = {p.relative_to(PLUGIN).as_posix(): p.read_bytes()
             for p in sorted(PLUGIN.rglob("*"))
             if p.is_file() and p.name != ".DS_Store" and "__pycache__" not in p.parts}
    if args.settings:
        files["skills/product-owner-skill-suite-settings/SKILL.md"] = settings_skill(args.settings).encode("utf-8")

    args.out.mkdir(parents=True, exist_ok=True)
    out = args.out / "product-owner-skill-suite.plugin"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(name, FIXED_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, data)
    errors = validate.validate_package(out)
    print("\n".join(f"ERROR {e}" for e in errors) if errors else f"OK  {out}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
