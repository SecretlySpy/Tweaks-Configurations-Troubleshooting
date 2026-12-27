# Multi-Agent Installation, Discovery & Cloud-Sandbox Guide

Deployment paths, cross-platform agent compatibility, and cloud-agent audit prompts for running `local-ai-stack` universally on any device or AI agent platform.

---

## 1. Universal Agent Skills Discovery Paths

`local-ai-stack` conforms strictly to the **Agent Skills open specification (`agentskills.io`)** (`name <= 64 chars`, `description <= 1024 chars`, `compatibility <= 500 chars`, UTF-8 without BOM, LF line endings, self-contained relative links).

| AI Agent Platform | Repo-Local Discovery Path (Preferred for Teams) | Global User Discovery Path | Notes |
| :--- | :--- | :--- | :--- |
| **Antigravity** | `.agents/skills/local-ai-stack/SKILL.md` | `~/.gemini/config/skills/local-ai-stack/SKILL.md` | Progressive disclosure; supports optional `hooks.json` `SessionStart` sync on local machines |
| **OpenAI Codex** | `.agents/skills/local-ai-stack/SKILL.md` | `~/.codex/skills/local-ai-stack/SKILL.md` | Reads standard `SKILL.md` frontmatter and linked `./references/*.md` on demand |
| **Grok Build** | `.grok/skills/local-ai-stack/SKILL.md` or `.agents/skills/local-ai-stack/SKILL.md` | `~/.grok/skills/local-ai-stack/SKILL.md` | Also scans `.codex/skills/`, `.claude/skills/`, and `.cursor/skills/` automatically |
| **Claude Code** | `.claude/skills/local-ai-stack/SKILL.md` | `~/.claude/skills/local-ai-stack/SKILL.md` | Standard `SKILL.md` progressive disclosure |
| **Cursor** | `.cursor/skills/local-ai-stack/SKILL.md` | `~/.cursor/skills/local-ai-stack/SKILL.md` | Works alongside `.cursor/rules/` |
| **Gemini CLI** | `.gemini/skills/local-ai-stack/SKILL.md` | `~/.gemini/skills/local-ai-stack/SKILL.md` | Standard `SKILL.md` discovery |
| **GitHub Copilot / Other Agents** | `.agents/skills/local-ai-stack/SKILL.md` or `.github/skills/local-ai-stack/SKILL.md` | Platform-specific skills folder or uploaded project bundle | Paste `SKILL.md` + relevant reference module if the platform only accepts flat custom instructions |

*Tip:* Placing the portable folder at `.agents/skills/local-ai-stack/` inside any Git repository makes it discoverable automatically by **Antigravity, OpenAI Codex, Grok Build**, and other Agent Skills-compliant tools from a single copy.

---

## 2. Cloud / Sandboxed Agent Protocol (No Direct Local Shell)

When running `local-ai-stack` inside a **cloud agent** (e.g., Codex Cloud, Grok Cloud, Claude Web, ChatGPT Projects) that cannot run commands directly on the user's computer:

1. **Ask the user which OS they are on** (Windows, macOS, Linux, ChromeOS) and give them the matching **read-only Phase 1 Audit snippet** below to paste back:
   - **Windows (PowerShell):**
     ```powershell
     Get-CimInstance Win32_Processor | Select Name,NumberOfCores,NumberOfLogicalProcessors
     Get-CimInstance Win32_ComputerSystem | Select @{N='RAM_GB';E={[math]::Round($_.TotalPhysicalMemory/1GB,2)}}
     Get-CimInstance Win32_VideoController | Select Name,Status,ConfigManagerErrorCode,DriverVersion
     (Get-Counter '\GPU Adapter Memory(*)\Dedicated Usage','\GPU Adapter Memory(*)\Shared Usage').CounterSamples | ? CookedValue -gt 1MB | Select InstanceName,@{N='MB';E={[math]::Round($_.CookedValue/1MB,1)}}
     ```
   - **macOS (Terminal):**
     ```bash
     sysctl -n machdep.cpu.brand_string; sysctl hw.physicalcpu hw.perflevel0.physicalcpu hw.memsize iogpu.wired_limit_mb 2>/dev/null; memory_pressure | head -n 10
     ```
   - **Linux (Terminal):**
     ```bash
     lscpu | grep -E "Model name|Core|Thread|NUMA|Flags"; free -h; ls /dev/dri/renderD* 2>/dev/null; lspci -vv | grep -A 12 -E "VGA|3D" | grep -E "VGA|3D|LnkSta:|Memory at"; nvidia-smi 2>/dev/null || rocm-smi --showmeminfo vram 2>/dev/null
     ```
   - **ChromeOS (Crostini Terminal):**
     ```bash
     lscpu | grep -E "Architecture|Model name|CPU\(s\)|Flags"; free -h; zramctl 2>/dev/null || cat /proc/swaps; glxinfo -B 2>/dev/null | grep -E "Device|OpenGL renderer"
     ```
2. **Analyze the pasted telemetry** using [inference-methodology.md](./inference-methodology.md) (Roofline, USE, Amdahl, Little's Law, KV-cache math) and [platform-tuning.md](./platform-tuning.md).
3. **Output exact, copy-ready commands and BOM-free JSON/YAML diffs** tailored to the user's hardware, explicitly separating:
   - Active iGPU redirection (Branch A) vs. 3-tier hardware-acceleration disable fallback (Branch B),
   - Per-tool config patches from [ai-tools-and-gpu-reclaim.md](./ai-tools-and-gpu-reclaim.md),
   - Before-vs.-After verification & benchmark commands.

---

## 3. Clean Portable Packaging & Reupload Workflow

Always separate the **Universal Portable Core** from any optional machine-local files before uploading to a cloud agent or copying to another device:

- **Universal Portable Core (upload/share these 8 files):**
  - `SKILL.md`
  - `references/inference-methodology.md`
  - `references/model-families-and-tuning.md`
  - `references/platform-tuning.md`
  - `references/ai-tools-and-gpu-reclaim.md`
  - `references/n8n-local-ai.md`
  - `references/agent-platforms.md`
  - `scripts/validate-and-export.py`
- **Optional Local Host Overlay (keep machine-local; omit when sharing):**
  - `references/local-host-profile.md` (machine-specific hardware baseline & auto-synced inventory)
  - Machine-specific inventory sync scripts or local OS lifecycle hooks

Run the cross-platform Python validator and exporter to run all 7 QA checks and build a verified standalone bundle + `.zip`:

```bash
python3 scripts/validate-and-export.py --qa
python3 scripts/validate-and-export.py --export ./dist/local-ai-stack --zip
```
