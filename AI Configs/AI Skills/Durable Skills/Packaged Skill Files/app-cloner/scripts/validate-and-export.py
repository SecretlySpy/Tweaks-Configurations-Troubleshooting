#!/usr/bin/env python3
"""Cross-platform 7-gate QA validator, unified MD compiler, and portable exporter for app-cloner.

Pure Python 3 standard library (zero external dependencies). Runs identically on
Windows, macOS, Linux, ChromeOS, and BSD/POSIX.

Usage:
  python3 scripts/validate-and-export.py --qa
  python3 scripts/validate-and-export.py --export /path/to/app-cloner --zip
  python3 scripts/validate-and-export.py --compile-unified /path/to/app-cloner.md
"""

from __future__ import annotations

import argparse
import ast
import pathlib
import re
import shutil
import sys
import zipfile

PORTABLE_FILES = [
    "SKILL.md",
    "references/methodology-and-frameworks.md",
    "references/windows.md",
    "references/macos.md",
    "references/linux.md",
    "references/chromeos-and-other.md",
    "references/ai-agent-apps-catalog.md",
    "references/agent-platforms.md",
    "scripts/validate-and-export.py",
    "scripts/preferences.py",
    "scripts/badges.py",
]

PORTABLE_MD_FILES = [f for f in PORTABLE_FILES if f.endswith(".md")]

UNIFIED_REF_ORDER = [
    ("ac-methodology-and-frameworks", "references/methodology-and-frameworks.md"),
    ("ac-windows", "references/windows.md"),
    ("ac-macos", "references/macos.md"),
    ("ac-linux", "references/linux.md"),
    ("ac-chromeos-and-other", "references/chromeos-and-other.md"),
    ("ac-ai-agent-apps-catalog", "references/ai-agent-apps-catalog.md"),
    ("ac-agent-platforms", "references/agent-platforms.md"),
]

HOST_LEAK_RULES = [
    ("HardcodedWindowsUserPath", re.compile(r"C:\\Users\\(?!<)[A-Za-z0-9._ -]+\\")),
    ("HardcodedPosixUserPath", re.compile(r"(?:/Users/|/home/)(?!<)[a-zA-Z0-9._-]+/")),
    ("HardcodedWindowsHostname", re.compile(r"\b(?:DESKTOP|LAPTOP|WIN)-[A-Z0-9]{5,}\b")),
    ("HardcodedEmailAddress", re.compile(r"\b[A-Za-z0-9._%+-]+@(?!example\.com\b)[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("HardcodedNonSystemDrive", re.compile(r"(?<![A-Za-z0-9_])[ABDEFGHI]:\\")),
]


def parse_frontmatter(text: str) -> tuple[dict[str, str], list[str]]:
    errors: list[str] = []
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}, ["Missing or malformed LF-delimited YAML frontmatter at top of SKILL.md"]

    fm_lines = match.group(1).splitlines()
    fields: dict[str, str] = {}
    current_key: str | None = None
    block_buf: list[str] = []

    def flush() -> None:
        nonlocal current_key, block_buf
        if current_key is not None:
            fields[current_key] = " ".join(x.strip() for x in block_buf if x.strip())
        current_key = None
        block_buf = []

    for line in fm_lines:
        if not line.strip():
            continue
        if not line.startswith(" "):
            flush()
            m = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)$", line)
            if not m:
                errors.append(f"Invalid YAML frontmatter line: {line!r}")
                continue
            key, val = m.group(1), m.group(2).strip()
            if val in (">-", ">", "|", "|-", ""):
                current_key = key
                block_buf = []
            else:
                fields[key] = val.strip("'\"")
        else:
            if current_key is None:
                errors.append(f"Unexpected indented frontmatter line: {line!r}")
            else:
                block_buf.append(line)
    flush()
    return fields, errors


def check_markdown_syntax(text: str) -> list[str]:
    issues: list[str] = []
    fence_count = len(re.findall(r"(?m)^[ \t]*```", text))
    if fence_count % 2 != 0:
        issues.append(f"Unbalanced fenced code blocks (found {fence_count} ``` markers)")
    return issues


def run_qa(skill_root: pathlib.Path) -> tuple[bool, list[str]]:
    report: list[str] = []
    all_passed = True

    def record(gate: str, ok: bool, detail: str) -> None:
        nonlocal all_passed
        status = "PASS" if ok else "FAIL"
        if not ok:
            all_passed = False
        report.append(f"[{status}] {gate}: {detail}")

    missing = [rel for rel in PORTABLE_FILES if not (skill_root / rel).is_file()]
    if missing:
        record("PORTABLE_FILES_PRESENT", False, f"Missing portable files: {missing}")
        return False, report

    # Gate 1: Agent Skills Open-Spec Frontmatter
    skill_text = (skill_root / "SKILL.md").read_text(encoding="utf-8")
    fm, fm_errors = parse_frontmatter(skill_text)
    name = fm.get("name", "")
    desc = fm.get("description", "")
    compat = fm.get("compatibility", "")

    if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name) or len(name) > 64:
        fm_errors.append(f"Invalid name {name!r} (must match ^[a-z0-9]+(-[a-z0-9]+)*$, <=64 chars)")
    if skill_root.name != name:
        fm_errors.append(f"Parent directory {skill_root.name!r} does not match frontmatter name {name!r}")
    if not desc or len(desc) > 1024:
        fm_errors.append(f"Invalid description length {len(desc)} (must be 1..1024 chars)")
    if not desc.startswith("Use when"):
        fm_errors.append("Description should start with 'Use when' for optimal skill discovery")
    if compat and len(compat) > 500:
        fm_errors.append(f"Compatibility length {len(compat)} exceeds 500 chars")
    record(
        "GATE_1_OPEN_SPEC_FRONTMATTER",
        len(fm_errors) == 0,
        f"name={name!r} ({len(name)}/64), description={len(desc)}/1024, compatibility={len(compat)}/500"
        if not fm_errors
        else "; ".join(fm_errors),
    )

    # Gate 2: Encoding (UTF-8 No-BOM) & LF Line Endings
    enc_errors: list[str] = []
    for rel in PORTABLE_FILES:
        raw = (skill_root / rel).read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            enc_errors.append(f"{rel}: has UTF-8 BOM")
        if b"\r\n" in raw:
            enc_errors.append(f"{rel}: contains CRLF line endings")
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            enc_errors.append(f"{rel}: invalid UTF-8 ({exc})")
    record(
        "GATE_2_ENCODING_AND_LF",
        len(enc_errors) == 0,
        f"All {len(PORTABLE_FILES)} portable files are UTF-8 without BOM and LF-only"
        if not enc_errors
        else "; ".join(enc_errors),
    )

    # Gate 3: Zero Host Leaks in Portable Core
    leak_errors: list[str] = []
    for rel in PORTABLE_MD_FILES:
        text = (skill_root / rel).read_text(encoding="utf-8")
        for rule_name, rx in HOST_LEAK_RULES:
            m = rx.search(text)
            if m:
                leak_errors.append(f"{rel}: matched {rule_name} ({m.group(0)!r})")
    record(
        "GATE_3_ZERO_HOST_LEAKS",
        len(leak_errors) == 0,
        "Zero personal usernames, hostnames, or hardcoded non-system drive letters in portable files"
        if not leak_errors
        else "; ".join(leak_errors),
    )

    # Gate 4: Relative Links & Markdown Fence Integrity
    link_errors: list[str] = []
    link_rx = re.compile(r"\[[^\]]+\]\((\./[^)#]+)(?:#[^)]+)?\)")
    for rel in PORTABLE_MD_FILES:
        p = skill_root / rel
        text = p.read_text(encoding="utf-8")
        for issue in check_markdown_syntax(text):
            link_errors.append(f"{rel}: {issue}")
        for m in link_rx.finditer(text):
            target = (p.parent / m.group(1)).resolve()
            if not target.is_file() or target not in {(skill_root / x).resolve() for x in PORTABLE_FILES}:
                link_errors.append(f"{rel}: broken relative link {m.group(1)!r}")
    record(
        "GATE_4_LINKS_AND_SYNTAX",
        len(link_errors) == 0,
        f"All relative links resolve and code fences balance across {len(PORTABLE_MD_FILES)} markdown files"
        if not link_errors
        else "; ".join(link_errors),
    )

    # Gate 5: Python Script Syntax Check
    py_errors: list[str] = []
    for rel in PORTABLE_FILES:
        if rel.endswith(".py"):
            try:
                ast.parse((skill_root / rel).read_text(encoding="utf-8"), filename=rel)
            except SyntaxError as exc:
                py_errors.append(f"{rel}: {exc}")
    record(
        "GATE_5_PYTHON_SYNTAX",
        len(py_errors) == 0,
        "All bundled Python scripts parse cleanly" if not py_errors else "; ".join(py_errors),
    )

    # Gate 6: Progressive Disclosure Budget (SKILL.md <= 250 lines)
    skill_lines = len(skill_text.splitlines())
    record(
        "GATE_6_PROGRESSIVE_BUDGET",
        skill_lines <= 250,
        f"SKILL.md is {skill_lines} lines (budget <= 250 lines; heavy details modularized in references/)",
    )

    # Gate 7: Cross-OS Coverage Check
    required_modules = [
        "references/methodology-and-frameworks.md",
        "references/windows.md",
        "references/macos.md",
        "references/linux.md",
        "references/chromeos-and-other.md",
        "references/ai-agent-apps-catalog.md",
        "references/agent-platforms.md",
    ]
    missing_mods = [m for m in required_modules if not (skill_root / m).is_file()]
    record(
        "GATE_7_MODULAR_OS_COVERAGE",
        len(missing_mods) == 0,
        "All 7 methodology, cross-OS, AI-app and platform modules present"
        if not missing_mods
        else f"Missing modules: {missing_mods}",
    )

    return all_passed, report


def compile_unified(skill_root: pathlib.Path, out_path: pathlib.Path) -> None:
    skill_text = (skill_root / "SKILL.md").read_text(encoding="utf-8")
    fm_match = re.match(r"^(---\n.*?\n---\n)(.*)$", skill_text, re.S)
    if not fm_match:
        raise ValueError("Malformed SKILL.md frontmatter")

    frontmatter = fm_match.group(1)
    body = fm_match.group(2).lstrip("\n")

    # Rewrite relative links to internal unified anchors
    anchor_map = {
        "./references/methodology-and-frameworks.md": "#ac-methodology-and-frameworks",
        "./references/windows.md": "#ac-windows",
        "./references/macos.md": "#ac-macos",
        "./references/linux.md": "#ac-linux",
        "./references/chromeos-and-other.md": "#ac-chromeos-and-other",
        "./references/ai-agent-apps-catalog.md": "#ac-ai-agent-apps-catalog",
        "./references/agent-platforms.md": "#ac-agent-platforms",
        "./methodology-and-frameworks.md": "#ac-methodology-and-frameworks",
        "./windows.md": "#ac-windows",
        "./macos.md": "#ac-macos",
        "./linux.md": "#ac-linux",
        "./chromeos-and-other.md": "#ac-chromeos-and-other",
        "./ai-agent-apps-catalog.md": "#ac-ai-agent-apps-catalog",
        "./agent-platforms.md": "#ac-agent-platforms",
    }
    for src_link, anchor in anchor_map.items():
        body = body.replace(f"({src_link})", f"({anchor})")

    parts = [
        frontmatter.rstrip("\n"),
        "",
        body.rstrip("\n"),
        "",
        "",
        "<!-- Portable references -->",
        "",
        "The modular OS and methodology reference manuals follow inline. Use the packaged edition for the optional QA and export script. Machine-local host overlays stay local.",
    ]

    for anchor_id, rel in UNIFIED_REF_ORDER:
        ref_text = (skill_root / rel).read_text(encoding="utf-8").strip()
        for src_link, anchor in anchor_map.items():
            ref_text = ref_text.replace(f"({src_link})", f"({anchor})")
        parts.extend(["", f'<a id="{anchor_id}"></a>', "", ref_text, ""])

    if out_path.exists() or out_path.is_symlink():
        raise FileExistsError(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("xb") as out:
        out.write(("\n".join(parts).rstrip("\n") + "\n").encode("utf-8"))
    print(f"Compiled unified single-file skill to: {out_path}")


def export_bundle(skill_root: pathlib.Path, export_dir: pathlib.Path, make_zip: bool) -> None:
    if export_dir.name != "app-cloner":
        raise ValueError("export directory must be named app-cloner")
    if export_dir.exists() or export_dir.is_symlink():
        raise FileExistsError(export_dir)
    zip_path = export_dir.with_suffix(".zip")
    if make_zip and (zip_path.exists() or zip_path.is_symlink()):
        raise FileExistsError(zip_path)
    export_dir.mkdir(parents=True, exist_ok=False)
    for rel in PORTABLE_FILES:
        src = skill_root / rel
        dst = export_dir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    print(f"Exported clean portable bundle ({len(PORTABLE_FILES)} files) to: {export_dir}")
    if make_zip:
        zip_path = export_dir.with_suffix(".zip")
        with zipfile.ZipFile(zip_path, "x", compression=zipfile.ZIP_DEFLATED) as zf:
            for rel in PORTABLE_FILES:
                zf.write(export_dir / rel, arcname=f"{export_dir.name}/{rel}")
        print(f"Created portable archive: {zip_path}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate, compile, and export app-cloner Durable Skill.")
    parser.add_argument("--qa", action="store_true", help="Run all 7 QA gates")
    parser.add_argument("--export", type=pathlib.Path, help="Export clean portable bundle directory")
    parser.add_argument("--zip", action="store_true", help="Also create a .zip alongside --export")
    parser.add_argument("--compile-unified", type=pathlib.Path, help="Compile single-file unified MD edition")
    args = parser.parse_args()

    skill_root = pathlib.Path(__file__).resolve().parent.parent

    if args.qa or args.export or args.compile_unified:
        ok, report = run_qa(skill_root)
        for line in report:
            print(line)
        if not ok:
            return 1
        if args.export:
            export_bundle(skill_root, args.export.absolute(), args.zip)
        if args.compile_unified:
            compile_unified(skill_root, args.compile_unified.absolute())
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
