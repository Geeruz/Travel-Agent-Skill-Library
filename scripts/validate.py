"""Validate the travel skill library: frontmatter, name/folder match, and relative links."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED = {
    "skill-router", "route-discovery", "historic-traffic-analysis",
    "future-traffic-prediction", "destination-climate", "weather-forecast-alerts",
    "local-sentiment", "tourist-experience", "seasonal-attractions", "itinerary-builder",
}
LINK = re.compile(r"\]\((\.{1,2}/[^)#\s]+)")
errors = []

found = set()
for skill_md in sorted((ROOT / "skills").glob("*/SKILL.md")):
    folder = skill_md.parent.name
    found.add(folder)
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{skill_md}: missing frontmatter")
        continue
    fm = dict(
        line.split(":", 1) for line in m.group(1).splitlines() if ":" in line
    )
    name = fm.get("name", "").strip()
    desc = fm.get("description", "").strip()
    if name != folder:
        errors.append(f"{skill_md}: name '{name}' != folder '{folder}'")
    if not desc:
        errors.append(f"{skill_md}: empty description")
    for link in LINK.findall(text):
        if not (skill_md.parent / link).resolve().exists():
            errors.append(f"{skill_md}: broken link {link}")

for md in [ROOT / "README.md", *(ROOT / "shared").glob("*.md")]:
    if md.exists():
        for link in LINK.findall(md.read_text(encoding="utf-8")):
            if not (md.parent / link).resolve().exists():
                errors.append(f"{md}: broken link {link}")

if found != EXPECTED:
    errors.append(f"skill set mismatch: missing={EXPECTED - found} extra={found - EXPECTED}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(found)} skills validated")
