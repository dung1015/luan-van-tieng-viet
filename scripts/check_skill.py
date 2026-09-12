#!/usr/bin/env python3
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
skill = root / "SKILL.md"
errors = []

if not skill.exists():
    errors.append("Missing SKILL.md")
else:
    text = skill.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append("SKILL.md must start with YAML frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        errors.append("SKILL.md frontmatter must be closed with ---")
    else:
        front = parts[1]
        if not re.search(r"^name:\s*\S+", front, re.M):
            errors.append("Missing name in frontmatter")
        if not re.search(r"^description:\s*.+", front, re.M):
            errors.append("Missing description in frontmatter")
        desc = re.search(r"^description:\s*(.+)", front, re.M)
        if desc and len(desc.group(1).strip()) < 80:
            errors.append("Description should be specific enough for triggering")

required = [
    "README.md",
    "STYLE_GUIDE.md",
    "STRUCTURE_TEMPLATE.md",
    "CITATION_GUIDE.md",
    "REVIEWER_CHECKLIST.md",
    "ANTI_PATTERNS.md",
    "ETHICS_AND_INTEGRITY.md",
    "DEFENSE_GUIDE.md",
]
for rel in required:
    if not (root / rel).exists():
        errors.append(f"Missing {rel}")

if not (root / "CHAPTER_TEMPLATES").exists():
    errors.append("Missing CHAPTER_TEMPLATES directory")
if not (root / "METHOD_GUIDES").exists():
    errors.append("Missing METHOD_GUIDES directory")

for p in root.rglob("*.md"):
    text = p.read_text(encoding="utf-8")
    if "�" in text:
        errors.append(f"Replacement character found in {p.relative_to(root)}")
    if "\u2014" in text:
        errors.append(f"Em dash found in {p.relative_to(root)}")

if errors:
    print("Skill validation failed:")
    for e in errors:
        print(f"- {e}")
    sys.exit(1)

print("Skill validation passed")
