# Multi-Agent Installation, Discovery & Cloud-Sandbox Guide

Deployment paths, cross-platform agent compatibility, and cloud-agent audit prompts for running `app-cloner` universally on any device or AI agent platform.

---

## 1. Universal Agent Skills Discovery Paths

`app-cloner` conforms strictly to the **Agent Skills open specification (`agentskills.io`)** (`name <= 64 chars`, `description <= 1024 chars`, `compatibility <= 500 chars`, UTF-8 without BOM, LF line endings, self-contained relative links, zero hardcoded personal host data in the portable core).

| AI Agent Platform | Repo-Local Discovery Path | Global User Discovery Path | Notes |
| :--- | :--- | :--- | :--- |
| **Antigravity** | `.agents/skills/app-cloner/SKILL.md` | `~/.gemini/config/skills/app-cloner/SKILL.md` | Progressive disclosure; inherit only after approved reviewed sync |
| **OpenAI Codex** | `.agents/skills/app-cloner/SKILL.md` | `~/.codex/skills/app-cloner/SKILL.md` | Standard `SKILL.md` frontmatter and linked `./references/*.md` |
| **Grok Build** | `.grok/skills/app-cloner/SKILL.md` or `.agents/skills/app-cloner/SKILL.md` | `~/.grok/skills/app-cloner/SKILL.md` | Also scans `.codex/skills/`, `.claude/skills/`, and `.cursor/skills/` |
| **Claude Code** | `.claude/skills/app-cloner/SKILL.md` | `~/.claude/skills/app-cloner/SKILL.md` | Standard `SKILL.md` progressive disclosure |
| **Cursor** | `.cursor/skills/app-cloner/SKILL.md` | `~/.cursor/skills/app-cloner/SKILL.md` | Works alongside `.cursor/rules/` |
| **Gemini CLI** | `.gemini/skills/app-cloner/SKILL.md` | `~/.gemini/skills/app-cloner/SKILL.md` | Standard `SKILL.md` discovery |
| **GitHub Copilot / Other Agents** | `.agents/skills/app-cloner/SKILL.md` or `.github/skills/app-cloner/SKILL.md` | Platform-specific skills folder or unified single-file `.md` | Use the `--compile-unified` single-file `.md` if the platform only accepts flat custom instructions |

---

## 2. Cloud / Sandboxed Agent Protocol (No Direct Local Shell)

When running `app-cloner` inside a cloud or read-only agent without local shell access:

1. Ask the user for their OS and target application, and give them the matching **read-only Phase 1 Audit snippet** to paste back:
   - **Windows (PowerShell):**
     ```powershell
     Get-PhysicalDisk | Select FriendlyName,MediaType,BusType,@{N='SizeGB';E={[math]::Round($_.Size/1GB,1)}}
     Get-Volume | ? DriveLetter | Select DriveLetter,FileSystem,@{N='FreeGB';E={[math]::Round($_.SizeRemaining/1GB,2)}}
     Get-Service seclogon | Select Name,Status,StartType
     # Inspect credential target labels locally; do not paste identifiers or secrets into chat.
     ```
   - **macOS (Terminal):**
     ```bash
     diskutil list physical; df -h / /Volumes/* 2>/dev/null
     ```
   - **Linux / ChromeOS Crostini (Terminal):**
     ```bash
     lsblk -d -o NAME,ROTA,TRAN,SIZE,MODEL; findmnt -o TARGET,FSTYPE,OPTIONS,AVAIL
     ```
2. Score storage tiers (SSD > HDD, non-system drive > system drive), verify Layer 3 credential isolation requirements without exposing account data, and confirm the target drive + Shared vs. Isolated plan before generating exact provisioning, launcher, inheritance-sync, and uninstall scripts.

---

## 3. Portable Packaging, QA Validation & Unified Compilation

Always separate the **Universal Portable Core** from machine-local overlays before sharing or uploading to another device:

- **Universal Portable Core (10 files):**
  - `SKILL.md`
  - `references/methodology-and-frameworks.md`
  - `references/windows.md`
  - `references/macos.md`
  - `references/linux.md`
  - `references/chromeos-and-other.md`
  - `references/ai-agent-apps-catalog.md`
  - `references/agent-platforms.md`
  - `scripts/validate-and-export.py`
  - `scripts/preferences.py`
- **Optional Local Host Overlay (keep machine-local; excluded from `--export`):**
  - `references/local-host-profile.md`

Use a fresh destination directory named app-cloner and fresh ZIP and unified output paths. Existing paths cause refusal and are preserved. Run the pure-Python 7-gate QA validator and exporter:

```bash
python3 scripts/validate-and-export.py --qa
python3 scripts/validate-and-export.py --export ./dist/app-cloner --zip
python3 scripts/validate-and-export.py --compile-unified ./dist/app-cloner.md
```

---

## 4. Cross-platform evidence handling and capability-aware icon tooling

Discover the actual agent's available local shell, supported image conversion utilities and application APIs. Use the external badge SVG helper on a trusted PNG as a portable starting point; validate native frame conversion and actual launcher/runtime display on the target. A cloud agent may validate fixtures and prepare a reviewed plan but cannot verify a local desktop by inference. Record the two user-confirmed Windows clone outcomes as verified on that device, separately from automated checks or any new platform trial. Do not export the reported host's private profile, account labels, logs or machine-specific paths. Other platform/app tests remain open.

### Qualifying sandbox capability before claims

Check actual dependencies rather than assuming tool presence implies execution. On the 1.1.2 test host Bubblewrap mount/PID/IPC isolation succeeded, but private D-Bus startup and network namespace initialization were blocked, and the default SVG-to-PNG delegate was missing. Do not attempt to weaken host policy or silently share the host keyring. Use optional installed Pillow with an explicitly identified trusted local font for fresh external PNG/ICO outputs if approved; otherwise retain SVG and mark conversion unavailable. Report simulated policy fixtures, observed sandbox behavior, blocked capabilities and existing verified device trials separately.
