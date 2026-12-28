---
name: app-cloner
description: >-
  Use when cloning, duplicating, or running multiple independent instances of
  desktop or AI agent applications (Antigravity, ChatGPT Desktop, Claude Desktop,
  Cursor, VS Code, Electron, or native apps) with separate login sessions,
  authorized shared memory/skills/plugins/preferences, verified update parity,
  distinct numbered icons, and SSD-prioritized non-system-drive storage across Windows, macOS, Linux,
  ChromeOS, and BSD/POSIX systems.
compatibility: >-
  Agent Skills open spec (agentskills.io). Works across Antigravity, OpenAI
  Codex, Grok Build, Claude Code, Cursor, Gemini CLI, GitHub Copilot, and
  sandboxed cloud agents on Windows, macOS, Linux, ChromeOS, and BSD/POSIX.
metadata:
  version: "1.1.2"
  portable: "true"
  platforms: "windows,macos,linux,chromeos,posix"
---

> Framework integration · App Cloner (app-cloner.md or installed app-cloner skill) supports authorized desktop and AI-app instance isolation, scoped inheritance, storage selection, update parity and verified rollback. Tech Companion owns OS provisioning, accounts, storage and permissions; AI Engineering & Prompt Specialist owns AI-agent integration; Coding Companion owns launcher and sync implementation. Local AI Stack supports hardware and inference tuning. Permission Asker governs complex execution and unapproved changes including system-drive fallback. Persistent Memory alone governs authorized owner/scope access, pause, erasure, concurrent writers and private 180-day recovery snapshots. Inherit approved non-secret data only; never propagate credentials, security or permission settings, schedules, or account identity. Use supported installation methods, stage and verify updates while idle, preserve local changes and report unavailable host access.

# App Cloner — Cross-Platform Isolated App Cloning & Knowledge Inheritance

Portable, cross-OS Durable Skill for cloning desktop and AI agent applications so each copy runs simultaneously with **separately verified login sessions and account state** while **inheriting explicitly authorized memory scopes, skills, rules, plugins, preferences and upstream updates**, stored by default on the **fastest available non-system local SSD**.

> **Modular Progressive-Disclosure References** — Load only the module(s) needed for the active OS or task:
> - **Methodologies, Frameworks & Security Model:** [methodology-and-frameworks.md](./references/methodology-and-frameworks.md)
> - **Windows Playbook (standard user, supported storage paths, DPAPI, robocopy):** [windows.md](./references/windows.md)
> - **macOS Playbook (APFS CoW Clones, Keychain / standard user isolation):** [macos.md](./references/macos.md)
> - **Linux Playbook (XDG/Temp/Downloads, D-Bus Keyring, `bwrap`/UID, `rsync`):** [linux.md](./references/linux.md)
> - **ChromeOS (Crostini/ARCVM) & BSD/POSIX Playbook:** [chromeos-and-other.md](./references/chromeos-and-other.md)
> - **AI Agent Apps Inheritance Catalog (Antigravity, ChatGPT, Claude, Cursor, etc.):** [ai-agent-apps-catalog.md](./references/ai-agent-apps-catalog.md)
> - **Multi-Agent Discovery, Cloud-Sandbox Fallback & Export Guide:** [agent-platforms.md](./references/agent-platforms.md)
> - *(Optional machine-local overlay: if `references/local-host-profile.md` exists alongside this skill and matches the current host, read it for local default drive/vault baselines; ignore it on all other machines.)*

---

## Multi-Agent Portability & Confirmation Rules

1. **Zero Hardcoded Host Assumptions:** Never hardcode usernames, hostnames, drive letters, or OS paths from another machine. Always run **Phase 1** dynamically on the live host.
2. **Confirm Before Complex Execution:** Before creating OS users, modifying system registries/profiles, altering ACLs, or changing storage layouts, summarize the target clone name, chosen fast drive, inherited vs. isolated paths, update mechanism, and rollback script, and get explicit user confirmation.
3. **Ask-Before-System-Drive Gate (Non-Negotiable):** Honor a verified compatible user-specified secondary drive first; otherwise prioritize non-system local SSDs (NVMe > SATA SSD > secondary HDD) over the system drive (`C:` on Windows / rootfs on POSIX). **Only** use the system drive if no suitable secondary storage exists or a documented/verified OS/app restriction requires it — and always **explain why and ask the user first** before falling back to the system drive.
4. **Never Break Login Sessions:** Syncing settings, skills, rules, plugins, or app binaries must **never** overwrite OS credential stores, DPAPI/Keychain/SecretService vaults, OAuth refresh tokens, browser sign-in cookies, `installation_id`, or per-account sync locks.
5. **Cloud / Sandboxed Fallback:** Without local shell access, provide the OS read-only audit commands from [agent-platforms.md](./references/agent-platforms.md), then generate exact scripts and verification checks.

---

## Non-negotiable integration boundaries

- Use normal licensed installations, supported app profiles or separately authenticated instances on devices and accounts the user controls. Respect license, organization and device policy. Do not use clones to bypass service limits, licensing, authentication, security controls or administration.
- Shared memory is opt-in for the same verified owner and exact authorized scopes. Default to private ledgers per owner/account. Use a trusted scope-checking adapter or a physically separate approved project-only store. Do not grant raw filesystem access to a mixed-scope vault, history, locks, secrets or another account. One writer transaction at a time, compatible runtime, deletion-first merge, pause/erasure honored everywhere. No automatic vendor-memory transfer.
- Inherit reviewed non-secret skills, rules, plugin packages and explicitly allowlisted ordinary UI preferences. Keep approval modes, sandbox/security flags, remote controls, integration credentials, executable commands, plugins' account state and schedules isolated. Do not weaken host permissions. Never copy inline API keys. Validate provenance and dependencies before activating copied code. Preserve unique local files and hold conflicting updates.
- Use approved existing recovery mechanisms and Persistent Memory's private checkpoints before mutation. Managed recovery backups expire at 180 days; delete on authorized maintenance or verified schedule, earlier on erasure. External provider history is subject to its own retention. Verify base before executing an approved restore; never restore expired or erased data.
- Prove app compatibility and actual independent sessions using benign test accounts and synthetic data. A storage or profile flag is not proof. No local access means no provisioning or verification claims.

## 5-Phase Cloning Workflow (Discover → Partition → Provision → Sync → Verify)

Execute these five phases in order for every cloning request:

### Phase 1 — Host Storage Tiering & 3-Layer App Audit
1. **Detect OS & Platform:** Identify Windows, macOS (Apple Silicon vs. Intel), Linux (distro + display server), ChromeOS (Crostini/ARCVM), or BSD/POSIX, and load the matching OS reference module.
2. **Rank Storage Devices (I/O-Tier Scoring):** Enumerate mounted local drives with media type (`NVMe SSD` > `SATA SSD` > `HDD`), bus speed, filesystem (`NTFS`, `APFS`, `ext4`/`btrfs`/`ZFS`), and free space. Select:
   - First: Any non-system drive explicitly specified by the user (verified healthy & compatible).
   - Otherwise: The **fastest secondary local SSD** with ample free space (preferring NVMe/SSD over HDD, and any healthy secondary local drive over the system drive).
   - Fallback: Only propose the system drive (`C:` / `/`) if no secondary drive exists or a specific OS/app restriction breaks relocation — explain the exact technical reason and wait for user approval.
3. **3-Layer State Audit:** Inspect the original application to map:
   - **Layer 1 (Process & Locks):** Executable path, version file/bundle plist, single-instance lock, IPC sockets, helper daemons (e.g., `language_server`).
   - **Layer 2 (Filesystem & High-Growth Paths):** Config/profile dirs, `Downloads`, `TEMP`/`TMP`, caches, logs, and AI agent knowledge dirs (memory vault, skills, rules, plugins, settings).
   - **Layer 3 (OS Secret & Identity Vault):** Check Windows Credential Manager (`cmdkey /list` target names only), macOS Keychain, or Linux `org.freedesktop.secrets`. **Never rely on `--user-data-dir` alone if Layer 3 stores shared OS-keyring tokens.**

### Phase 2 — "Shared Brain, Isolated Identity" Partition Design
Load [methodology-and-frameworks.md](./references/methodology-and-frameworks.md) and [ai-agent-apps-catalog.md](./references/ai-agent-apps-catalog.md):
- **Shared / Inherited Plane (Live Sync or Single Shared Folder):**
  - **Persistent Memory Vault:** Use only the verified same-owner, approved scope through a trusted adapter or a separate approved project-only store. Do not expose raw mixed-scope ledgers, snapshots, locks or private account data.
  - **Skills, Rules & Non-Secret Plugins:** Sync reviewed, approved non-secret manifests and files with a staged three-way comparison. Keep clone-only entries, record conflicts and never activate unapproved code.
  - **Retroactive Global Settings:** Copy only explicitly approved ordinary UI preference keys. Keep permission presets, execution policies, sandbox flags, remote-control identity, schedules, account and plugin credentials unchanged.
- **Strictly Isolated Plane (Per-Clone Private):**
  - OS Credential Manager / Keychain / Secret Service vault, OAuth refresh tokens, plugin OAuth secrets, browser sign-in profiles/cookies, lockfiles, `installation_id`, conversations/local state, downloads, temp files, and caches.

### Phase 3 — OS-Native Isolation & 4-Path Redirection
Follow the loaded OS module to provision the clone cleanly:
1. Create a supported isolation boundary: standard Windows/macOS users, app-supported independent profiles, or tested Linux private D-Bus/UID/namespace and XDG paths; ChromeOS supported Crostini or profile isolation. Use visibly administered accounts. Never conceal accounts or modify unsupported OS profile paths by default.
2. **4-Path Redirection on Chosen Drive:** Place eligible app binaries, app data/profile, downloads, and temporary/cache directories on the chosen non-system SSD using supported settings. Preserve mandatory OS profile/runtime paths; explain the exception and obtain explicit system-drive approval before provisioning.
3. Apply least-privilege ACLs to exact dedicated targets, preserving OS-managed ACLs and avoiding broad recursive resets. Use supported interactive authentication or explicitly approved OS-native credential storage limited to the launching owner. Do not store or expose raw credentials.
4. Create a clean **Uninstall / Rollback** script alongside the launcher.
5. Assign a stable clone number and distinct high-contrast numbered badge on the external launcher and, where vendor-supported and verified, on the running window/taskbar/dock. Keep generated icons in a separate private clone Icons directory; never modify signed binaries or protected vendor resources. Follow the visual-identity framework in [methodology-and-frameworks.md](./references/methodology-and-frameworks.md).

### Phase 4 — Pull-Through Update Parity & Retroactive Inheritance Launcher
Build a single-click launcher (Desktop / Start Menu / `.app` / `.desktop`) that executes three fast pre-launch stages before starting the clone:
1. **Binary Update Sync:** Verify official upstream version, signature/digest and app packaging. Prefer native updater or shared supported binaries. If a copy is permitted, stage a new dedicated binary-only directory while idle, verify manifest and dependencies, perform a checked activation and keep a bounded rollback checkpoint. Never mirror or delete live data.
2. **Retroactive Config, Rules, Skills & Plugins Sync:** Use reviewed manifests, safe per-key preference merging and checked writes. Preserve local additions, hold conflicts, never copy credentials, schedules, security or execution permissions. Verify idle status, prior hash, recovery and readback.
3. **Isolated Launch:** Start the clone under its verified OS identity/keyring. Prompt for credentials when needed, preserve vendor security prompts and verify the actual UI/session and supported visual identity after any update.

### Phase 5 — 6-Point Closed-Loop Verification Gate
Never declare a clone complete without observed verification of all six checks:
1. **Process & Identity Separation:** Confirm original and clone processes run simultaneously under distinct OS users/namespaces/PIDs.
2. **Credential & Session Isolation:** Test two authorized accounts without exposing credentials; verify both remain signed in before and after a scoped sync. Results apply to the tested version and host only.
3. **Storage Placement:** Check eligible redirected paths and measure unintended system-drive growth; verify approved required system paths remain intact.
4. **Shared Memory, Skills, Rules, Plugins & Settings Parity:** Test allowed project-only read/write and denied unrelated scopes, unchanged approvals/credentials/schedules, approved sync and preservation of clone-only entries.
5. **Downloads & Temp Redirection:** Confirm eligible paths resolve to the chosen SSD; verify any approved mandatory system-path exceptions.
6. **Cold-Restart Persistence & Update-Check Dry Run:** Relaunch, verify expected account and legitimate prompts, compare versions, simulate manifest diff and rollback in a safe fixture. Verify distinctive shortcut and running-window labels/icons where supported; record each unsupported surface separately.

---

## Evidence and portability status

**Verified on the user's Windows device (2026-12-28):** The user explicitly confirmed Antigravity's successful real-device cloning report for both Antigravity and ChatGPT Desktop. Treat these as verified successful local clone outcomes, with Antigravity's handover as implementation evidence. Exact app/OS builds, independently replayed checks and per-feature evidence for ChatGPT Desktop were not provided. Do not treat a local workaround as a supported universal procedure or infer that every six-point gate was independently measured. Keep testing open for other builds, devices, operating systems and applications. Run the specific app's six gates on the actual target before making new success claims. See [ai-agent-apps-catalog.md](./references/ai-agent-apps-catalog.md) for the parameterized reference blueprint and limitations.

**1.1.2 sandbox qualification (2026-12-28):** 39 executable checks covering twenty hypothetical platform-policy cases, eight synthetic app-named workloads (not vendor schemas), six fault-injection/recovery fixtures, two Linux filesystem/process tests, one numeric-input regression and two raster icon tests. Linux Bubblewrap user/PID/IPC/mount isolation passed against synthetic files; the environment blocked D-Bus session startup and network namespace creation, so neither private keyrings nor network isolation was verified. No native app or other OS was run. Windows user-confirmed outcomes above remain unchanged. See the integration evidence for reproducible details.

## Cross-OS Quick Decision Matrix

| OS | Best Credential Isolation | Storage & 4-Path Redirection | Update Parity Mechanism | Primary Gotcha |
| :--- | :--- | :--- | :--- | :--- |
| **Windows** | Standard OS user or vendor-supported independent profiles; verified credential isolation | Supported application data/download/cache settings on secondary NTFS SSD; preserve default Windows profiles | Official installer/updater or staged binary-only copy while idle | Store/MSIX profile relocation unsupported; use supported paths; approval for system-drive exceptions |
| **macOS** | Standard OS user + Fast User Switching; vendor-supported profiles where proven isolated | Secondary APFS SSD for eligible data; preserve OS-managed home/keychain paths unless supported | Verified signed bundle or native updater | Custom HOME/Keychain alone does not prove isolation; do not alter signed bundle |
| **Linux** | Private `dbus-run-session` + isolated keyring, or `bwrap`/dedicated UID + Wayland/X11 forward | Secondary NVMe/SSD mount (`lsblk ROTA=0`); `HOME`, `XDG_*`, `TMPDIR`, `user-dirs.dirs` | Shared read-only upstream binary/Flatpak or staged checked copy | Shared session `DBUS_SESSION_BUS_ADDRESS` leaks `org.freedesktop.secrets` |
| **ChromeOS** | Crostini isolated `HOME`/`dbus-run-session`/`bwrap`; ARCVM Work Profile for Android | Crostini SSD storage or removable SSD (verify `exec`/symlink support first!) | Upstream `apt`/Flatpak binary shared read-only or pre-launch `rsync` | Removable FUSE mounts often set `noexec`/no symlinks — test before relocating binaries |
| **BSD / POSIX** | Separate UID (`doas`/`su`) or Jail + private `dbus-run-session` | Secondary SSD/ZFS dataset (`zfs clone`) + `XDG_*` / `TMPDIR` | Read-only base binary or ZFS snapshot clone + pre-launch `rsync` | Missing `XDG_RUNTIME_DIR` permissions (`0700`) break IPC/Wayland |

---

## Automated QA, Unified Compilation & Portable Export

Use a fresh export directory named app-cloner, a fresh optional ZIP path, and a fresh unified Markdown path. The helper refuses existing destinations; choose another output path and do not delete or overwrite user content. Use `python3 scripts/badges.py trusted.png new-badge.svg 2 64` for a fresh external icon fixture (trusted input, no native app changes). If an SVG rasterizer is unavailable, the optional Pillow helper accepts an explicit trusted font and can directly write a fresh PNG or seven-frame ICO, e.g. `python3 scripts/badges.py trusted.png new-badge.ico 2 256 --font /path/to/trusted-bold.ttf`. Pillow is optional; do not install it without existing authorization. Check native icon display independently. Run `scripts/validate-and-export.py` after any edit to verify all 7 QA gates, compile a single-file edition, or export a standalone portable `.zip`:

```bash
python3 scripts/validate-and-export.py --qa
python3 scripts/validate-and-export.py --export /path/to/export/app-cloner --zip
```
