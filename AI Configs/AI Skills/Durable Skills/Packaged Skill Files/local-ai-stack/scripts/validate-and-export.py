#!/usr/bin/env python3
"""Cross-platform 7-gate QA validator and portable bundle exporter for local-ai-stack.

Pure Python 3 standard library (zero external dependencies). Runs identically on
Windows, macOS, Linux, and ChromeOS.

Usage:
  python3 scripts/validate-and-export.py --qa
  python3 scripts/validate-and-export.py --export /path/to/local-ai-stack --zip
"""

from __future__ import annotations

import argparse
import pathlib
import re
import shutil
import sys
import zipfile

PORTABLE_FILES = [
    "SKILL.md",
    "references/inference-methodology.md",
    "references/model-families-and-tuning.md",
    "references/platform-tuning.md",
    "references/ai-tools-and-gpu-reclaim.md",
    "references/n8n-local-ai.md",
    "references/agent-platforms.md",
    "scripts/validate-and-export.py",
]

PORTABLE_MD_FILES = [f for f in PORTABLE_FILES if f.endswith(".md")]

HOST_LEAK_RULES = [
    ("PersonalUserOrAccount", re.compile(r"(?:[A-Z]:[\\/]Users[\\/]|/(?:Users|home)/)(?!Public\b|node\b|Shared\b|<)[\w.-]+", re.I)),
    ("Hostname", re.compile(r"\b(?:DESKTOP|LAPTOP)-[A-Z0-9]{7,}\b", re.I)),
    ("HardcodedDriveLetter", re.compile(r"(?<![A-Za-z0-9_])[ABDEFGHI]:\\")),
    ("SingleHostHardware", re.compile(r"(?i)\b(?:my|this host.s) (?:GPU|CPU|board) is [a-z0-9-]+")),
    ("HardcodedMsixPublisherHash", re.compile(r"3jh4kjrg4dzr2|2p2nqsd0c76g0|zpdnekdrzrea0|8wekyb3d8bbwe")),
    ("HostOnlySyncScriptRef", re.compile(r"sync-local-ai-skill\.ps1|ai-mode\.ps1")),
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


def check_katex_and_fences(text: str) -> list[str]:
    issues: list[str] = []
    fence_count = len(re.findall(r"(?m)^[ \t]*```", text))
    if fence_count % 2 != 0:
        issues.append(f"Unbalanced fenced code blocks (found {fence_count} ``` markers)")

    # Strip fenced code blocks (including indented list blocks), inline code spans, and valid LaTeX math spans
    no_code = re.sub(r"(?ms)^[ \t]*```[^\n]*\n.*?^[ \t]*```[ \t]*$", "", text)
    no_code = re.sub(r"`[^`\n]+`", "", no_code)
    no_math = re.sub(r"\$\$.*?\$\$", "", no_code, flags=re.S)
    no_math = re.sub(r"\$[^$\n]+\$", "", no_math)
    stray = re.findall(r"(?<!\\)\$", no_math)
    if stray:
        issues.append(f"Found {len(stray)} unescaped stray '$' outside code/math spans")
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

    # Verify all portable core files exist first
    missing = [rel for rel in PORTABLE_FILES if not (skill_root / rel).is_file()]
    if missing:
        record("PORTABLE_FILES_PRESENT", False, f"Missing portable files: {missing}")
        return False, report

    # Gate 1: Agent Skills Open-Spec Frontmatter
    skill_md_path = skill_root / "SKILL.md"
    skill_text = skill_md_path.read_text(encoding="utf-8")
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

    # Gate 3: Relative Link Integrity (must resolve STRICTLY inside portable core)
    portable_set = {(skill_root / rel).resolve() for rel in PORTABLE_FILES}
    link_errors: list[str] = []
    total_links = 0
    for rel in PORTABLE_MD_FILES:
        src = skill_root / rel
        txt = src.read_text(encoding="utf-8")
        for m in re.finditer(r"\]\((\.\.?/[^)#\s]+)\)", txt):
            total_links += 1
            target = (src.parent / m.group(1)).resolve()
            if not target.is_file():
                link_errors.append(f"{rel} -> {m.group(1)} (missing)")
            elif target not in portable_set:
                link_errors.append(f"{rel} -> {m.group(1)} (links outside portable core)")
    record(
        "GATE_3_LINK_INTEGRITY",
        len(link_errors) == 0,
        f"All {total_links} relative markdown links resolve strictly within the portable core"
        if not link_errors
        else "; ".join(link_errors),
    )

    # Gate 4: PII & Host-Specific Leak Scan (excluding this validator script itself)
    leak_errors: list[str] = []
    for rel in PORTABLE_MD_FILES:
        txt = (skill_root / rel).read_text(encoding="utf-8")
        for rule_name, pattern in HOST_LEAK_RULES:
            hits = pattern.findall(txt)
            if hits:
                leak_errors.append(f"{rel}: {rule_name} ({hits[:3]})")
    record(
        "GATE_4_PII_AND_HOST_LEAKS",
        len(leak_errors) == 0,
        "No configured host patterns detected in portable markdown"
        if not leak_errors
        else "; ".join(leak_errors),
    )

    # Gate 5: Markdown & KaTeX Hygiene
    md_errors: list[str] = []
    for rel in PORTABLE_MD_FILES:
        txt = (skill_root / rel).read_text(encoding="utf-8")
        for issue in check_katex_and_fences(txt):
            md_errors.append(f"{rel}: {issue}")
    record(
        "GATE_5_MARKDOWN_AND_KATEX",
        len(md_errors) == 0,
        "Balanced fenced code blocks and clean KaTeX math across all portable markdown files"
        if not md_errors
        else "; ".join(md_errors),
    )

    # Gate 6: Size & Context Budget
    budget_errors: list[str] = []
    sizes_summary: list[str] = []
    for rel in PORTABLE_MD_FILES:
        p = skill_root / rel
        size = p.stat().st_size
        lines = len(p.read_text(encoding="utf-8").splitlines())
        sizes_summary.append(f"{p.name}={size}B/{lines}L")
        if rel == "SKILL.md":
            if size > 14336 or lines > 200:
                budget_errors.append(f"SKILL.md exceeds budget ({size}B / {lines}L vs 14336B / 200L)")
        elif size > 18432:
            budget_errors.append(f"{rel} exceeds 18432B reference budget ({size}B)")
    record(
        "GATE_6_SIZE_AND_BUDGET",
        len(budget_errors) == 0,
        ", ".join(sizes_summary) if not budget_errors else "; ".join(budget_errors),
    )

    # Gate 7: Universal Cross-Platform, Framework & Multi-Agent Coverage
    combined = "\n".join((skill_root / rel).read_text(encoding="utf-8") for rel in PORTABLE_MD_FILES)
    required_terms = [
        "Windows", "macOS", "Linux", "ChromeOS",
        "Roofline", "USE Method", "RED Method", "Amdahl", "Gustafson", "Universal Scalability Law", "Little's Law",
        "PagedAttention", "RadixAttention", "Chunked Prefill", "EAGLE", "YaRN",
        "AWQ", "GPTQ", "SmoothQuant", "EXL3", "Min-P", "DRY", "GBNF",
        "Qwen", "Gemma", "Llama", "DeepSeek", "Mistral", "Phi-4",
        "Model Lifecycle", "Supersession", "Self-Healing", "registry.ollama.ai",
        "Branch A", "Branch B", "Tier 1", "Tier 2", "Tier 3",
        "Antigravity", "OpenAI Codex", "Grok Build", "Claude Code", "Cursor", "Gemini CLI",
        "Ollama", "LM Studio", "Bionic", "Hermes", "Perplexity", "n8n",
        "llama.cpp", "ik_llama.cpp", "llama-swap", "MLX", "vLLM", "SGLang", "ExLlamaV3",
        "macmon", "nvtop",
    ]
    missing_terms = [t for t in required_terms if t.lower() not in combined.lower()]
    record(
        "GATE_7_UNIVERSAL_COVERAGE",
        len(missing_terms) == 0,
        f"Verified all {len(required_terms)} required OSes, frameworks, policies, agent platforms, and AI runtimes"
        if not missing_terms
        else f"Missing required terms: {missing_terms}",
    )

    return all_passed, report


def export_portable(skill_root: pathlib.Path, dest_dir: pathlib.Path, make_zip: bool) -> bool:
    if dest_dir.name != "local-ai-stack":
        print(f"ERROR: Export target directory basename must be 'local-ai-stack' (got {dest_dir.name!r})", file=sys.stderr)
        return False

    if dest_dir.exists():
        raise FileExistsError(dest_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)

    for rel in PORTABLE_FILES:
        src = skill_root / rel
        dst = dest_dir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        # Normalize LF & UTF-8 no-BOM on export
        text = src.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
        dst.write_bytes(text.encode("utf-8"))

    print(f"Exported {len(PORTABLE_FILES)} portable core files to: {dest_dir}")

    # Re-run full 7-gate QA directly on the exported standalone copy
    ok, report = run_qa(dest_dir)
    print("\n=== STANDALONE EXPORT 7-GATE QA ===")
    for line in report:
        print(line)
    if not ok:
        return False

    if make_zip:
        zip_path = dest_dir.parent / f"{dest_dir.name}.zip"
        if zip_path.exists():
            raise FileExistsError(zip_path)
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for rel in PORTABLE_FILES:
                full = dest_dir / rel
                arcname = f"{dest_dir.name}/{rel}"
                zf.write(full, arcname=arcname)
        print(f"Created verified portable archive: {zip_path} ({zip_path.stat().st_size} bytes)")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="7-gate QA validator and portable exporter for local-ai-stack.")
    parser.add_argument("--root", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parent.parent, help="Skill root directory")
    parser.add_argument("--qa", action="store_true", help="Run 7-gate QA against the skill directory")
    parser.add_argument("--export", type=pathlib.Path, help="Export clean portable core to target .../local-ai-stack directory and re-run QA")
    parser.add_argument("--zip", action="store_true", help="Also create <export>.zip alongside the exported folder")
    args = parser.parse_args()

    if not args.qa and not args.export:
        args.qa = True

    ok = True
    if args.qa:
        print(f"=== 7-GATE QA ({args.root}) ===")
        qa_ok, report = run_qa(args.root)
        for line in report:
            print(line)
        ok = ok and qa_ok

    if args.export:
        exp_ok = export_portable(args.root, args.export.resolve(), args.zip)
        ok = ok and exp_ok

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
