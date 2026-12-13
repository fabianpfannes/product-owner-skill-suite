#!/usr/bin/env python3
"""Validate the Product Owner Skill Suite source and the built plugin.

Usage:
    python scripts/validate.py                                # check the source
    python scripts/validate.py dist/product-owner-skill-suite.plugin     # also check a built plugin

Checks:
  - SKILL.md frontmatter: starts on line 1, has name + description, name rules,
    description length, no XML tags, only keys the Claude app accepts
  - every .md file a skill names exists in that skill
  - every skill carries an up-to-date copy of the files in shared/
  - nothing works in Claude Code only (${CLAUDE_PLUGIN_ROOT} is not available in the app)
  - plugin.json and marketplace.json agree
  - built plugin: manifest at the root, every skill valid
Exit code 0 when everything passes, 1 otherwise.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PLUGIN = REPO / "plugin"
SKILLS = PLUGIN / "skills"
SHARED = REPO / "shared"

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
APP_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
RESERVED = ("anthropic", "claude")
MD_REF = re.compile(r"`([\w./-]+\.md)`|\]\(([\w./-]+\.md)\)")
# Files a skill may name that are not inside its own folder: the user's own settings, never shipped.
OUTSIDE_OK = {"product-owner-skill-suite-settings.md", "SKILL.md"}
COPY_NOTE = "<!-- Copy of shared/{name}, made by scripts/build.py. Edit that file, not this copy. -->\n\n"


def skill_dirs():
    return sorted(d for d in SKILLS.iterdir() if d.is_dir())


def shared_copy(source):
    return COPY_NOTE.format(name=source.name) + source.read_text(encoding="utf-8")


def parse_frontmatter(text):
    """Minimal parser for single-line `key: value` frontmatter."""
    if not text.startswith("---\n"):
        return None, "frontmatter must start with '---' on line 1"
    end = text.find("\n---", 4)
    if end == -1:
        return None, "frontmatter is not closed with '---'"
    fields = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if line[0] in " \t":  # nested value (e.g. metadata); keep the key only
            continue
        key, sep, value = line.partition(":")
        if not sep:
            return None, f"cannot parse frontmatter line: {line!r}"
        fields[key.strip()] = value.strip().strip('"').strip("'")
    return fields, None


def check_frontmatter(skill_name, text):
    errors = []
    fm, err = parse_frontmatter(text)
    if err:
        return [err]
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not name:
        errors.append("frontmatter has no 'name'")
    elif not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"name {name!r}: 1-64 chars, lowercase letters, digits, single hyphens")
    elif name != skill_name:
        errors.append(f"name {name!r} does not match folder {skill_name!r}")
    if any(r in name for r in RESERVED):
        errors.append(f"name {name!r} contains a reserved word")
    if not desc:
        errors.append("frontmatter has no 'description'")
    elif len(desc) > 1024:
        errors.append(f"description is {len(desc)} chars (max 1024)")
    if re.search(r"<[^>]*>", desc):
        errors.append("description contains an XML/HTML tag")
    if ": " in desc or " #" in desc:
        errors.append("description contains ': ' or ' #', which breaks strict YAML parsers")
    extra = set(fm) - APP_KEYS
    if extra:
        errors.append(f"frontmatter keys not accepted by the Claude app: {sorted(extra)}")
    return errors


def check_references(skill_dir, files):
    """Every .md file a skill names must exist in that skill ."""
    present = {p.relative_to(skill_dir).as_posix() for p in files}
    names = {Path(p).name for p in present}
    errors = []
    for f in files:
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for m in MD_REF.finditer(line):
                ref = m.group(1) or m.group(2)
                base = Path(ref).name
                if base in OUTSIDE_OK or ref in present or base in names:
                    continue
                errors.append(f"{f.relative_to(skill_dir)}:{i}: names `{ref}`, which this skill does not contain")
    return errors


def validate_skill_dir(skill_dir):
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{skill_dir.name}: no SKILL.md"]
    files = sorted(skill_dir.rglob("*.md"))
    errors = [f"SKILL.md: {e}" for e in check_frontmatter(skill_dir.name, skill_md.read_text(encoding="utf-8"))]
    for f in files:
        if "${CLAUDE_PLUGIN_ROOT}" in f.read_text(encoding="utf-8"):
            errors.append(f"{f.relative_to(skill_dir)}: uses ${{CLAUDE_PLUGIN_ROOT}}, which the Claude app doesn't have")
    return errors + check_references(skill_dir, files)


def check_shared_copies(skill_dir):
    errors = []
    for source in sorted(SHARED.glob("*.md")):
        copy = skill_dir / "references" / source.name
        if not copy.is_file() or copy.read_text(encoding="utf-8") != shared_copy(source):
            errors.append(f"references/{source.name} differs from shared/{source.name}: run scripts/build.py")
    return errors


def validate_source():
    errors = []
    try:
        plugin = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        market = json.loads((REPO / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return [f"manifest: {e}"]
    entries = {p["name"]: p for p in market.get("plugins", [])}
    entry = entries.get(plugin.get("name"))
    if entry is None:
        errors.append(f"marketplace.json has no entry named {plugin.get('name')!r}")
    elif (REPO / entry["source"]).resolve() != PLUGIN.resolve():
        errors.append(f"marketplace source {entry['source']!r} is not ./plugin")
    if not skill_dirs():
        errors.append("no skills found in plugin/skills")
    for d in skill_dirs():
        errors += [f"{d.name}/{e}" for e in validate_skill_dir(d) + check_shared_copies(d)]
    return errors


def validate_package(path):
    import tempfile
    path = Path(path)
    try:
        zf = zipfile.ZipFile(path)
    except (OSError, zipfile.BadZipFile) as e:
        return [f"{path.name}: {e}"]
    with zf, tempfile.TemporaryDirectory() as tmp:
        zf.extractall(tmp)
        root = Path(tmp)
        if not (root / ".claude-plugin" / "plugin.json").is_file():
            return [f"{path.name}: no .claude-plugin/plugin.json at the root"]
        skills = sorted(d for d in (root / "skills").iterdir() if d.is_dir())
        return [f"{path.name}: {d.name}/{e}" for d in skills for e in validate_skill_dir(d)]


def main(argv):
    errors = validate_source()
    for pkg in argv:
        errors += validate_package(pkg)
    for e in errors:
        print(f"ERROR {e}")
    print(f"\nChecked: {', '.join(['plugin source', *(Path(p).name for p in argv)])}")
    print("PASS" if not errors else f"FAIL ({len(errors)} errors)")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
