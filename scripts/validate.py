#!/usr/bin/env python3
"""Validate skill structure: frontmatter, required files, no placeholder text."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
errors = []
for rel in ["README.md", "CHECKLIST.md", "LICENSE",
            "skills/competition-research-first/SKILL.md"]:
    if not (root / rel).is_file():
        errors.append(f"missing {rel}")
skill = root / "skills/competition-research-first/SKILL.md"
if skill.is_file():
    text = skill.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append("SKILL.md: missing YAML frontmatter")
    else:
        for key in ("name:", "description:"):
            if key not in m.group(1):
                errors.append(f"SKILL.md frontmatter missing {key}")
for md in root.rglob("*.md"):
    if re.search(r"\b(TODO|FIXME|Lorem ipsum)\b", md.read_text(encoding="utf-8")):
        errors.append(f"{md.relative_to(root)}: placeholder text")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("ok: skill structure valid")
