"""Validate a portable source tree or an exported skill directory."""
import argparse
import re
import sys
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE / "AI Skills/Durable Skills/Packaged Skill Files/persistent-memory/scripts"))
from memory import route


def inventory(path):
    section = path.read_text(encoding="utf-8").split("## Framework acceptance\n")
    if len(section) != 2:
        raise ValueError(f"Missing or repeated inventory in {path}")
    lines = re.findall(r"^([a-z0-9-]+(?:, [a-z0-9-]+)+)\.$", section[1], re.M)
    if len(lines) != 1:
        raise ValueError(f"Ambiguous inventory in {path}")
    names = lines[0].split(", ")
    if len(names) != len(set(names)):
        raise ValueError("Duplicate approval")
    return set(names)


def identity(path):
    text = path.read_text(encoding="utf-8-sig")
    if not text.startswith("---\n"):
        raise ValueError(f"Missing frontmatter in {path}")
    header, end, body = text[4:].partition("\n---\n")
    data = yaml.safe_load(header)
    if not end or not body.strip() or not isinstance(data, dict) or not data.get("description"):
        raise ValueError(f"Incomplete contract in {path}")
    if len(re.findall("^name:", header, re.M)) != 1:
        raise ValueError(f"Ambiguous name in {path}")
    return data["name"]


def validate(names, expected):
    found = set(names)
    duplicates = {n for n in found if names.count(n) > 1}
    if duplicates or found != expected:
        raise ValueError(f"missing={expected-found}, unexpected={found-expected}, duplicates={duplicates}")


def check(root):
    expected = inventory(BASE / "AIO.md")
    for doc in ("AGENTS.md", "Project-Operating-Directives.md", "master_command.md", "AI Skills/_INDEX.md"):
        if inventory(BASE / doc) != expected:
            raise ValueError(f"Inventory drift in {doc}")
    if (root / "AI Skills").is_dir():
        paths = [p for p in (root / "AI Skills").glob("*/Unified MD Skill Files/*.md") if p.name != "_INDEX.md"]
        names = [identity(p) for p in paths]
        packages = list((root / "AI Skills").glob("*/Packaged Skill Files/*/SKILL.md"))
        if set(packages) != set((root / "AI Skills").glob("*/Packaged Skill Files/**/SKILL.md")):
            raise ValueError("Unexpected nested skill")
        validate([identity(p) for p in packages], set(names))
        for source in paths:
            name = identity(source)
            package = source.parents[1] / "Packaged Skill Files" / name / "SKILL.md"
            if identity(package) != name:
                raise ValueError(f"Package mismatch for {source}")
        names.extend(p.stem.lower() for p in (root / "AIO.md", root / "AGENTS.md") if p.is_file())
    else:
        names = [identity(p) for p in root.glob("*/SKILL.md")]
    validate(names, expected)
    count = 0
    for name in names:
        for intent, answer in (("artifact", name), ("external", "general-inquiry-research"),
                               ("recall", "persistent-memory")):
            if route(intent, name) != answer:
                raise ValueError((name, intent))
            count += 1
    print(f"{count} deterministic routes across {len(names)} identities using bundled engine. "
          f"Behavioral target only: {17*len(names)+72}")
    return set(names)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=BASE)
    check(parser.parse_args().root)
