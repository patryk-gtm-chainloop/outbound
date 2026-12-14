#!/usr/bin/env python3
"""Package the skills as a plugin zip for claude.ai.

Source of truth stays in CLAUDE.md, .claude/skills/ and docs/. The package
gets skills/<name>/SKILL.md, with the docs copied into each skill that reads
them (references/) so the paths work outside this repo. CLAUDE.md is not
loaded by a plugin, so it ships in every skill as references/outbound-rules.md
and each SKILL.md is told to read it first.
"""
import json, re, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
manifest = ROOT / ".claude-plugin" / "plugin.json"
meta = json.loads(manifest.read_text())
out = ROOT / "dist" / f"{meta['name']}-{meta['version']}.zip"
out.parent.mkdir(exist_ok=True)
docs = {p.name: p.read_text() for p in sorted((ROOT / "docs").glob("*.md"))}
RULES = "outbound-rules.md"
docs[RULES] = (ROOT / "CLAUDE.md").read_text().replace(
    "The skills live in `.claude/skills/`.",
    "These rules are shared by every skill of the outbound plugin.")
READ_RULES = (f"Before anything else, read `references/{RULES}`. It holds the rules "
              "shared by every outbound skill, and they apply here as if written "
              "in this file.\n\n")


def add_rules_pointer(text):
    """Put the pointer to the shared rules right after the first heading."""
    head, sep, body = text.partition("\n# ")
    title, nl, rest = body.partition("\n")
    return f"{head}{sep}{title}\n\n{READ_RULES}{rest.lstrip(chr(10))}"

with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr(".claude-plugin/plugin.json", manifest.read_text())
    for skill in sorted((ROOT / ".claude" / "skills").glob("*/SKILL.md")):
        name = skill.parent.name
        text = skill.read_text()
        used = sorted(set(re.findall(r"docs/([\w-]+\.md)", text)) | {RULES})
        text = add_rules_pointer(re.sub(r"docs/([\w-]+\.md)", r"references/\1", text))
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
