"""Build a new portable test/export tree from approved sources."""
import shutil
import sys
from pathlib import Path

from registry import BASE, check, identity

def build(root):
    names = check(BASE)
    root.mkdir(parents=True, exist_ok=False)
    directives = BASE / "Project-Operating-Directives.md"
    skills = BASE / "AI Skills"
    sources = {identity(p): p for p in skills.glob("*.md") if p.name != "_INDEX.md"}
    for name in sorted(names):
        folder = root / ("skill-" + name)
        if name == "persistent-memory":
            shutil.copytree(BASE / "Persistent Memory", folder, ignore=shutil.ignore_patterns("__pycache__"))
            continue
        refs = folder / "references"
        refs.mkdir(parents=True)
        shutil.copyfile(directives, refs / directives.name)
        if name in sources:
            body = sources[name].read_text(encoding="utf-8").replace(
                "../Project-Operating-Directives.md", "references/Project-Operating-Directives.md")
        else:
            source = BASE / (name.upper() + ".md")
            body = source.read_text(encoding="utf-8")
            body = f"---\nname: {name}\ndescription: {body.splitlines()[0][2:]}\n---\n\n" + body
            if name == "aio":
                body += "\n## Exported skill invocations\n\nUse these handles where supported. Preserve ownership and scope.\n"
                for key, path in sorted(sources.items()):
                    body += f"- `${key}` maps to `{path.name}`\n"
        (folder / "SKILL.md").write_text(body, encoding="utf-8", newline="\n")
    check(root)


if __name__ == "__main__":
    build(Path(sys.argv[1]))
