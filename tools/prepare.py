#!/usr/bin/env python3
"""Prepare content/ (a checkout of the SWRPG GM Vault) for Quartz.

- index.md (the homepage) from "GM Vault.md".
- `modified` dates from each note's `archived` property: the vault is checked
  out shallow, and git date lookups slowed the build threefold.
- The Planet lookup Base only works in Obsidian's sidebar, so it's dropped and
  the homepage says so instead of linking it.
"""
import pathlib, re, sys

content = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "content")
ARCHIVED = re.compile(r"^archived: (\S+)$", re.M)
for note in content.rglob("*.md"):
    text = note.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        continue
    head, sep, body = text[4:].partition("\n---\n")
    m = ARCHIVED.search(head)
    if m and sep and not re.search(r"^modified:", head, re.M):
        note.write_text(f"---\n{head}\nmodified: {m.group(1)}\n---\n{body}", encoding="utf-8")

(content / "Bases" / "Planet lookup.base").unlink(missing_ok=True)
home = (content / "GM Vault.md").read_text(encoding="utf-8")
home = home.replace("[[Planet lookup.base|Planet lookup]]", "the Planet lookup Base (Obsidian only)")
(content / "index.md").write_text(home, encoding="utf-8")
print("prepared", content)
