"""Validate the minimal portable skill layout; not a semantic or safety proof."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
STAGES = ("Scan", "Plan", "Push", "Review", "Ship")
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def validate_skill(path: Path) -> list[str]:
    errors = []
    name = path.parent.name
    raw = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", raw, re.S)
    if match is None:
        return [f"{path}: missing delimited frontmatter"]
    metadata, body = match.groups()
    names = re.findall(r"^name:\s*(\S+)\s*$", metadata, re.M)
    descriptions = re.findall(r"^description:[ \t]*(\S[^\n]*)$", metadata, re.M)
    if names != [name] or not NAME.fullmatch(name) or len(name) > 64:
        errors.append(f"{path}: name must match its directory (lowercase kebab-case, <=64 chars)")
    if len(descriptions) != 1 or len(descriptions[0].strip()) > 1024:
        errors.append(f"{path}: expected one nonempty single-line description (<=1024 chars)")
    if not body.strip():
        errors.append(f"{path}: missing skill instructions")
    if name == "sven":
        stages = re.findall(r"^## ([1-5])\. (\w+)\s*$", body, re.M)
        if stages != [(str(i), stage) for i, stage in enumerate(STAGES, 1)]:
            errors.append(f"{path}: canonical stage headings missing, duplicated or out of order")
        if not (path.parent / "references" / "ship.md").is_file():
            errors.append(f"{path}: missing shipping reference")
    return errors


def validate_repository(root: Path) -> list[str]:
    skills = root / "skills"
    paths = sorted(skills.glob("*/SKILL.md"))
    errors = []
    if not (skills / "sven" / "SKILL.md").is_file():
        errors.append("Missing canonical skills/sven/SKILL.md")
    if skills.is_dir():
        for directory in sorted(skills.iterdir()):
            if directory.is_dir() and not directory.name.startswith("."):
                if not (directory / "SKILL.md").is_file():
                    errors.append(f"{directory}: missing SKILL.md")
    for path in paths:
        errors.extend(validate_skill(path))
    return errors


if __name__ == "__main__":
    failures = validate_repository(ROOT)
    if failures:
        print("\n".join(failures), file=sys.stderr)
        sys.exit(1)
    print("Skill layout validation passed.")
