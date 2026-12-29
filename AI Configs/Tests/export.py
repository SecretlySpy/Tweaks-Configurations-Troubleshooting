"""Build a new portable test/export tree from approved sources."""
import shutil
import sys
from pathlib import Path

from registry import BASE, check, identity

def build(root):
    names = check(BASE)
    if root.exists():
        raise FileExistsError(f"Export destination already exists: {root}")
    root.parent.mkdir(parents=True, exist_ok=True)
    root.mkdir(exist_ok=False)
    directives = BASE / "Project-Operating-Directives.md"
    skills = BASE / "AI Skills"
    sources = {identity(p): p for p in skills.glob("*/Unified MD Skill Files/*.md") if p.name != "_INDEX.md"}
    for name in sorted(names):
        folder = root / ("skill-" + name)
        if name in sources:
            package = sources[name].parents[1] / "Packaged Skill Files" / name
            shutil.copytree(package, folder, ignore=shutil.ignore_patterns("__pycache__"))
            continue
        refs = folder / "references"
        refs.mkdir(parents=True)
        shutil.copyfile(directives, refs / directives.name)
        if name in ("aio", "agents"):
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
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python -B Tests/export.py NEW_EXPORT_DIRECTORY")
    build(Path(sys.argv[1]))
