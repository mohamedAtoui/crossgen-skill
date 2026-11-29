"""Validate an installed skill without model calls or third-party packages."""
from pathlib import Path
import argparse
import re


def validate(root: Path) -> list[str]:
    errors = []
    entry = root / "SKILL.md"
    if not entry.is_file():
        return ["missing SKILL.md"]
    text = entry.read_text()
    if not text.startswith("---\n") or "\nname: crossgen\n" not in text:
        errors.append("missing skill frontmatter/name")
    for stage in range(9):
        if f"### Stage {stage}" not in text:
            errors.append(f"missing stage {stage}")
    for relative in re.findall(r"`((?:references|examples)/[^`]+\.md)`", text):
        if not (root / relative).is_file():
            errors.append(f"missing resource: {relative}")
    for relative in ("references/prompts.md", "references/scoring-rubric.md", "examples/clinic.md"):
        if not (root / relative).is_file():
            errors.append(f"incomplete installation: {relative}")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = validate(args.path)
    for error in errors:
        print(error)
    print("Skill package valid." if not errors else "Skill package incomplete.")
    raise SystemExit(bool(errors))
