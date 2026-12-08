#!/usr/bin/env python3
"""Package the skills as a plugin zip for claude.ai.

Source of truth stays in .claude/skills/ and docs/. The package gets
skills/<name>/SKILL.md, with the docs copied into each skill that reads
them (references/) so the paths work outside this repo.
"""
import json, re, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
manifest = ROOT / ".claude-plugin" / "plugin.json"
meta = json.loads(manifest.read_text())
out = ROOT / "dist" / f"{meta['name']}-{meta['version']}.zip"
out.parent.mkdir(exist_ok=True)
docs = {p.name: p.read_text() for p in sorted((ROOT / "docs").glob("*.md"))}

with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr(".claude-plugin/plugin.json", manifest.read_text())
    for skill in sorted((ROOT / ".claude" / "skills").glob("*/SKILL.md")):
        name = skill.parent.name
        text = skill.read_text()
        used = sorted(set(re.findall(r"docs/([\w-]+\.md)", text)))
        text = re.sub(r"docs/([\w-]+\.md)", r"references/\1", text)
        z.writestr(f"skills/{name}/SKILL.md", text)
        pending = list(used)
        seen = set()
        while pending:
            d = pending.pop()
            if d in seen:
                continue
            seen.add(d)
            body = docs[d]
            pending += re.findall(r"docs/([\w-]+\.md)", body)
            z.writestr(f"skills/{name}/references/{d}",
                       re.sub(r"docs/([\w-]+\.md)", r"references/\1", body))
print(out)
