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
> - **Methodologies, Frameworks & Security Model:** [methodology-and-frameworks.md](#ac-methodology-and-frameworks)
> - **Windows Playbook (standard user, supported storage paths, DPAPI, robocopy):** [windows.md](#ac-windows)
> - **macOS Playbook (APFS CoW Clones, Keychain / standard user isolation):** [macos.md](#ac-macos)
> - **Linux Playbook (XDG/Temp/Downloads, D-Bus Keyring, `bwrap`/UID, `rsync`):** [linux.md](#ac-linux)
> - **ChromeOS (Crostini/ARCVM) & BSD/POSIX Playbook:** [chromeos-and-other.md](#ac-chromeos-and-other)
> - **AI Agent Apps Inheritance Catalog (Antigravity, ChatGPT, Claude, Cursor, etc.):** [ai-agent-apps-catalog.md](#ac-ai-agent-apps-catalog)
> - **Multi-Agent Discovery, Cloud-Sandbox Fallback & Export Guide:** [agent-platforms.md](#ac-agent-platforms)
> - *(Optional machine-local overlay: if `references/local-host-profile.md` exists alongside this skill and matches the current host, read it for local default drive/vault baselines; ignore it on all other machines.)*

---

## Multi-Agent Portability & Confirmation Rules

1. **Zero Hardcoded Host Assumptions:** Never hardcode usernames, hostnames, drive letters, or OS paths from another machine. Always run **Phase 1** dynamically on the live host.
2. **Confirm Before Complex Execution:** Before creating OS users, modifying system registries/profiles, altering ACLs, or changing storage layouts, summarize the target clone name, chosen fast drive, inherited vs. isolated paths, update mechanism, and rollback script, and get explicit user confirmation.
3. **Ask-Before-System-Drive Gate (Non-Negotiable):** Honor a verified compatible user-specified secondary drive first; otherwise prioritize non-system local SSDs (NVMe > SATA SSD > secondary HDD) over the system drive (`C:` on Windows / rootfs on POSIX). **Only** use the system drive if no suitable secondary storage exists or a documented/verified OS/app restriction requires it — and always **explain why and ask the user first** before falling back to the system drive.
4. **Never Break Login Sessions:** Syncing settings, skills, rules, plugins, or app binaries must **never** overwrite OS credential stores, DPAPI/Keychain/SecretService vaults, OAuth refresh tokens, browser sign-in cookies, `installation_id`, or per-account sync locks.
5. **Cloud / Sandboxed Fallback:** Without local shell access, provide the OS read-only audit commands from [agent-platforms.md](#ac-agent-platforms), then generate exact scripts and verification checks.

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
Load [methodology-and-frameworks.md](#ac-methodology-and-frameworks) and [ai-agent-apps-catalog.md](#ac-ai-agent-apps-catalog):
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
5. Assign a stable clone number and distinct high-contrast numbered badge on the external launcher and, where vendor-supported and verified, on the running window/taskbar/dock. Keep generated icons in a separate private clone Icons directory; never modify signed binaries or protected vendor resources. Follow the visual-identity framework in [methodology-and-frameworks.md](#ac-methodology-and-frameworks).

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

**Verified on the user's Windows device (2026-12-28):** The user explicitly confirmed Antigravity's successful real-device cloning report for both Antigravity and ChatGPT Desktop. Treat these as verified successful local clone outcomes, with Antigravity's handover as implementation evidence. Exact app/OS builds, independently replayed checks and per-feature evidence for ChatGPT Desktop were not provided. Do not treat a local workaround as a supported universal procedure or infer that every six-point gate was independently measured. Keep testing open for other builds, devices, operating systems and applications. Run the specific app's six gates on the actual target before making new success claims. See [ai-agent-apps-catalog.md](#ac-ai-agent-apps-catalog) for the parameterized reference blueprint and limitations.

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


<!-- Portable references -->

The modular OS and methodology reference manuals follow inline. Use the packaged edition for the optional QA and export script. Machine-local host overlays stay local.

<a id="ac-methodology-and-frameworks"></a>

# App Cloning Methodologies, Frameworks & Security Principles

Foundational systems-engineering principles, isolation models, storage optimization algorithms, and verification contracts that power `app-cloner` across every operating system.

---

## 1. The 3-Layer State Isolation Taxonomy

Desktop applications — especially modern Electron, Chromium, and AI agent apps — store state across **three distinct OS layers**. Cloning fails whenever an approach isolates only Layer 1 or Layer 2 while leaving Layer 3 shared.

| Layer | What Lives Here | Failure Mode If Unisolated | Required Isolation Mechanism |
| :--- | :--- | :--- | :--- |
| **Layer 1: Process, Locks & IPC** | Single-instance lockfiles, Chromium `SingletonLock`/`SingletonSocket`, named pipes, `language_server` / RPC daemon ports | Launching the clone focuses the original window or exits immediately | Distinct `userData` / `XDG_RUNTIME_DIR` + dynamic ephemeral ports + OS user/namespace isolation |
| **Layer 2: Filesystem & High-Growth Paths** | App binaries, user config, `AppData`/`~/.config`, `Downloads`, `TEMP`/`TMP`, Chromium caches, conversation DBs | Cross-instance file corruption, SQLite lock errors, system drive (`C:` / `/`) exhaustion | Dedicated non-system SSD root containing profile, binaries, `Downloads`, `TEMP`, and caches |
| **Layer 3: OS Secret & Identity Vault** | Windows Credential Manager + DPAPI, macOS Keychain, Linux `org.freedesktop.secrets` (D-Bus), browser OAuth cookie jar | **Cross-account forced logout**: signing into Account #2 overwrites Account #1's unified OAuth token (`gemini:antigravity-unified`, etc.) | Distinct OS user SID/UID, isolated Keychain, or private `dbus-run-session` + isolated keyring |

**Golden Rule:** Never claim an app supports independent multi-account login via `--user-data-dir` alone until Layer 3 (OS credential vault) has been explicitly inspected and proven isolated.

---

## 2. The "Shared Brain, Isolated Identity" Partition Contract

Cloned AI agent apps need two opposing properties simultaneously: **shared intelligence & behavior** (so each clone inherits only its approved knowledge scopes, skills, rules, plugins and UI preferences) alongside **independently verified account separation** (so Account #1 and Account #2 never collide or log each other out).

```text
+-------------------------------------------------------------------+
|                     SHARED KNOWLEDGE PLANE                        |
|  (Approved shared project scope — verified owner)    |
|  • Approved same-owner project store / adapter (scoped R/W)        |
|  • Approved Rules & Skills (checked staged sync)        |
|  • Approved Plugin Packages & Manifests (reviewed staged sync)    |
|  • Allowlisted ordinary UI preferences only  |
|  • Verified vendor binaries (supported updater / staged sync)  |
+-------------------------------------------------------------------+
                 ||  STRICT BOUNDARY (NEVER CROSS)  ||
+-------------------------------------------------------------------+
|                    ISOLATED IDENTITY PLANE                        |
|  (Strictly Private Per Clone — Zero Cross-Clone Read/Write)       |
|  • OS Credential Vault / DPAPI / Keychain / Secret Service        |
|  • OAuth Tokens, Plugin Account Secrets & Browser Cookie Profiles |
|  • Lockfiles, installation_id, Unique Hostnames & Sync Cursors    |
|  • Scheduled Background Sidecars (prevent N× duplicate cron runs) |
|  • Local Conversations, Caches, Downloads & TEMP/TMP Scratch      |
+-------------------------------------------------------------------+
```

### Surgical Settings-Merge Principles
1. Copy only reviewed non-secret leaf preferences using the safe pure helper described in ai-agent-apps-catalog.md. Scope and screen every field. Preserve all destination-specific credentials, permission/security settings, schedules, plugin credentials/registries and remote controls. Never copy a whole settings section merely because it is named non-account.
2. Compare current source and target hashes and require idle status. Use a bounded private checkpoint, write atomically where supported, verify readback. Keep destination-only files; hold conflicts. Follow the Persistent Memory 180-day recovery and erasure policy for controlled backups.
3. Share the same-owner approved project scope by a trusted adapter or physically separate scoped store. Never grant raw mixed-vault ACLs or transfer private vendor-side memory between accounts.

## 3. Storage I/O-Tier Scoring & System-Drive Protection Framework

To keep the OS system drive (`C:` on Windows, `/` on POSIX) fast and unclogged while maximizing clone startup and cache responsiveness, score all candidate storage targets deterministically in **Phase 1**:

### Tier Priority Ladder
1. **Tier 0 (Explicit User Override):** Any local non-system drive explicitly requested by the user (verified healthy, writable, and filesystem-compatible).
2. **Tier 1 (Optimal Default — Secondary Local NVMe SSD):** Non-system local drive on NVMe/PCIe bus (`ROTA=0`, `BusType=NVMe`) with adequate free space (recommended ≥ 5 GB + 3× app binary size).
3. **Tier 2 (Fast Default — Secondary Local SATA/USB4 SSD):** Non-system local solid-state drive (`MediaType=SSD` / `ROTA=0`) with full ACL & symlink/hardlink support (`NTFS`, `APFS`, `ext4`, `btrfs`, `XFS`, `ZFS`).
4. **Tier 3 (Capacity Fallback — Secondary Local HDD):** Non-system mechanical drive (`MediaType=HDD` / `ROTA=1`) — used only when no secondary SSD is available; disclose expected slower cold-launch/cache I/O compared to SSD.
5. **Tier 4 (Last Resort — System Drive `C:` / rootfs):** **Blocked by default.** Use **only** when:
   - No viable secondary local drive exists, **or**
   - Relocating a specific directory/executable onto the secondary drive triggers a verified OS/app failure (e.g., `noexec` FUSE mount, missing ACL/symlink support on exFAT/FAT32, or hardcoded OS security restriction).
   - **Mandatory Gate:** Always explain the exact technical reason and obtain explicit user approval before writing clone binaries, profiles, downloads, or temp files to the system drive.

### The 4-Path Redirection Contract
Every clone must redirect **all four** storage-growth vectors onto the chosen non-system drive whenever technically supported:
1. **Application Binaries (`App/`):** Standalone mirrored copy (or zero-copy CoW clone / read-only bind) on the target drive.
2. **User Profile & App Data (`Profile/`, `AppData/`, `~/.config/`, `~/.local/share/`):** App-supported isolated data on the target drive; preserve mandatory OS profile paths and require approved system-drive exceptions. Windows Store apps do not support relocated OS profiles.
3. **Download Location (`Downloads/`, `XDG_DOWNLOAD_DIR`):** Explicitly configured so files downloaded inside the cloned app or its isolated OAuth browser never accumulate on the system drive.
4. **Temporary & Cache Data (`TEMP`/`TMP`, `TMPDIR`, `XDG_CACHE_HOME`, Electron `Cache`/`GPUCache`):** Explicitly routed to the target drive so temp extractions, installers, and browser caches stay off the system drive.

*Filesystem Compatibility Check:* Before placing profiles or binaries on a secondary drive, verify the filesystem supports POSIX permissions/symlinks (Linux/macOS) or NTFS ACLs (Windows). Reject `FAT32`/`exFAT` for OS profiles and executable sandboxes (they lack ACLs and symlinks), explaining why to the user.

---

## 4. Pull-Through Idempotent Update-Parity Model

Aim for verified compatible update parity without updater conflicts:

1. **Single Authoritative Updater:** The original installation remains the sole upstream updater. Prefer a supported native updater. For vendor-supported portable copies, a dedicated updater may own a read-only binary directory; preserve required app updater behavior.
2. **Pre-Launch Version/Digest Gate:** Every clone shortcut runs a proportional wrapper that compares the original app's version marker (`version` file, `Info.plist` `CFBundleVersion`, package version, or binary SHA-256) against the clone's copy.
3. **Idle-Only Staged Update:** When versions differ:
   - Check if any process is actively running from the clone's `App/` path.
   - If running: log a warning and skip binary overwrite until the clone closes (avoiding half-updated DLLs/shared objects).
   - If idle: verify provenance and stage a binary-only copy (e.g., robocopy or rsync without delete into a fresh directory, or APFS CoW where supported), compare manifest, then activate by a supported mechanism with rollback. Copy operations alone are not atomic.
4. **Minimize Impact on Clone State:** Separate binaries and profile paths; reverify login and workspace compatibility after every update.

---

## 5. Defense-in-Depth & Least-Privilege Security Model

- Use documented, visible standard accounts and supported app profiles. Do not hide administrative changes, bypass controls or use service restriction evasion.
- Separate credentials, accounts, sessions and permissions. Do not store plaintext or pass passwords as command arguments. Use supported login, OS-controlled credential storage only if explicitly approved, and preserve prompts.
- Configure least-privilege access only to dedicated paths. Verify real access for each identity, including negative tests for unrelated scopes. Avoid broad ACL resets or exposing a raw mixed-scope memory vault.
- Prepare a rollback plan and retain private checkpoints for at most 180 days, with authorized cleanup and deletion priority. Before removing a clone, verify target identity, preview affected paths, preserve approved artifacts and unrelated state, obtain approval for removals and verify. Never remove shared records automatically.

## 6. The 6-Point Closed-Loop Clone Integrity Verification Gate

Adapted from USE/RED systems verification and TDD verification-before-completion — **never claim a clone is ready until all 6 checks pass with observed output**:

| Gate | What Is Verified | Pass Criterion |
| :--- | :--- | :--- |
| **G1: Live Process Isolation** | OS process table while Original + Clone run simultaneously | Observed supported account, profile or namespace separation and distinct relevant instance locks; shared read-only executable permitted |
| **G2: Credential & Session Independence** | Layer 3 vault & sign-in persistence | Signing into Account #2 leaves Account #1 signed in; running retroactive settings sync leaves Account #2 signed in |
| **G3: Zero System-Drive Spill** | Check system drive (`C:\Users`, `/home`, `/tmp`) after launch | Eligible paths use approved SSD; documented necessary system paths match user-approved exception; no unintended growth |
| **G4: Shared Knowledge Inheritance** | Memory vault R/W + rules/skills/plugins/settings diff | Approved scope access and denied unrelated scopes; reviewed change propagates without overwriting clone-local assets on launch |
| **G5: 4-Path Redirection** | Active runtime env (`USERPROFILE`/`HOME`, `Downloads`, `TEMP`/`TMP`/`TMPDIR`, caches) | All eligible paths resolve to approved SSD; verify approved system-path exceptions |
| **G6: Cold-Restart & Update Check** | Close clone cleanly, inspect logs, relaunch via desktop shortcut | Expected authentication prompts, no unresolved fatal log errors, intact login session, version parity confirmed |

---

## 7. Visual identity (5B framework) and taskbar/dock differentiation

Give each clone a persistent number (original is unbadged, clones start at 2). Keep an approved per-app registry of allocated numbers; do not reuse an active number, and retain the number on updates. Display the number in the clone name, shortcut and supported live window labeling to help prevent account mix-ups. Do not mistake a visual label for authentication or actual account isolation.

Composite a bottom-right circular badge, white ring and bold white numeral, with a dark numeral outline where needed for readability. At 16–32 px use a badge about 58–64% of icon width; at larger sizes about 52%. Test light/dark backgrounds, small icon sizes, multiple digits and visual accessibility. Preserve the original icon as a trusted input; never extract or redistribute assets without authorization.

| Clone | Color | Base hex |
| --- | --- | --- |
| 2 | Royal Blue | #2563EB |
| 3 | Emerald Green | #059669 |
| 4 | Vivid Purple | #7C3AED |
| 5 | Amber Orange | #D97706 |
| 6 | Crimson Rose | #E11D48 |
| 7 | Cyan Teal | #0891B2 |
| 8 | Fuchsia Magenta | #C026D3 |
| 9 | Indigo | #4F46E5 |

From clone 10 cycle the palette from blue; the numeral and unique label remain mandatory because colors repeat. The pure standard-library helper in scripts/badges.py produces an external SVG from a trusted PNG, with deterministic geometry for sizes 16–1024 and numbers 2–999. It refuses existing outputs; it does not allocate identities, install icons, alter apps, or claim that every shell renders SVG. Use approved local conversion tools for ICO/ICNS/PNG, validate frame sizes, render and visually inspect each surface. Check converter dependencies with a synthetic sample first; the 1.1.2 sandbox's ImageMagick SVG delegate was unavailable. When Pillow and an explicit trusted font are available, scripts/badges.py can directly generate a supersampled external PNG or multi-frame ICO (16, 24, 32, 48, 64, 128 and 256 px) without converting SVG. Decode only trusted bounded single-frame PNGs, never overwrite output, and validate the result. This does not establish native shell appearance or ICNS conversion. Never use color alone, never claim contrast ratios without measurement.

Three independent surfaces: (1) external generated icon and shortcut, (2) shell grouping and pinning only where the vendor supports a distinct application identity, (3) runtime window badge where supported. Verify each independently; if runtime icon cannot be supported without modifying the vendor package or injecting code, leave it unchanged and use distinct shortcut/window names or separate desktop sessions. Keep master icon assets in Icons outside App; verify and re-register external launcher metadata after a checked update, without writing to signed or protected package content.

### Update and inheritance refinements

Compare version markers as a fast preflight, but verify the actual staged manifest and trusted package integrity before activating; no assumed timing or zero-spill guarantees. Prefer official updates or supported shared read-only binaries. When authorized portable copies are supported, stage into a fresh dedicated binary-only path while idle; do not use destructive mirror operations against a live or mixed data path. Assess helper processes, writer locks, and access failures together; unknown idle state means defer. Use explicitly allowed leaf preference keys, UTF-8 serialization and checked atomic writes with private recoverable baselines. A vendor's cloud memory remains per account; local scoped continuity never merges cloud accounts. Record source and destination version, approved scope, conflicts, before/after hashes, expiry and rollback result.


<a id="ac-windows"></a>

# Windows App Cloning Playbook (Windows 10 / 11 / Enterprise LTSC)

Windows procedure using supported standard OS users, app-specific storage, Windows credential isolation and verified binary syncing — zero third-party kernel drivers required.

---

## 1. Phase 1 — Windows Storage I/O-Tier Audit

Run this read-only audit first to select the fastest non-`C:` NTFS SSD (never guess drive letters):

```powershell
# Rank physical disks by MediaType (SSD > HDD) and BusType (NVMe > SATA > USB)
Get-PhysicalDisk | Select-Object DeviceId, FriendlyName, MediaType, BusType,
    @{N='SizeGB';E={[math]::Round($_.Size/1GB,1)}} | Format-Table -AutoSize

# Map partitions to drive letters, filesystem, and free space
Get-Partition | Where-Object DriveLetter | ForEach-Object {
    $vol = Get-Volume -DriveLetter $_.DriveLetter -ErrorAction SilentlyContinue
    [PSCustomObject]@{
        Drive      = "$($_.DriveLetter):"
        DiskNumber = $_.DiskNumber
        FileSystem = $vol.FileSystem
        Label      = $vol.FileSystemLabel
        FreeGB     = [math]::Round($vol.SizeRemaining/1GB, 2)
    }
} | Sort-Object Drive | Format-Table -AutoSize
```

**Selection Rule:**
- Pick a compatible user-specified non-system drive first (if NTFS with adequate space), else the fastest non-`C:` **NTFS SSD** (`NVMe` > `SATA SSD` > `HDD`).
- Reject `FAT32`/`exFAT` for Windows user profiles (NTFS ACLs are mandatory for `NTUSER.DAT`, `AppData\Local\Microsoft\Credentials`, and DPAPI `Protect`).
- Verify `Secondary Logon` (`seclogon`) service exists: `Get-Service seclogon`.
- Review Windows Credential Manager locally for relevant target labels only if authorized. Do not collect or transmit identifying labels or secret values.

---

## 2. Supported Windows storage and identity design

Windows Credential Manager and DPAPI can be scoped to an OS account. A distinct app user-data directory alone does not establish separate credentials. Prefer native independent profiles if the vendor supports them; otherwise create an ordinary, visible standard Windows account through supported Windows Settings or organization-approved administration. Verify sign-in, account policy and NTFS security. Do not create hidden accounts by default or change password lifetime policy.

Microsoft documents that moving Users or an individual profile can leave Store apps unsupported. Keep default Windows user profile and ProgramData paths, including for Store/MSIX targets. Do not perform ProfileImagePath or ProfilesDirectory registry relocation as a default. If an existing manually moved profile is broken, use supported recovery guidance, an authorized backup and a spare test environment. Avoid editing registry hives or deleting duplicate folders without backup and scope verification.

Use secondary NTFS storage for vendor-supported install locations, app data, downloads and scratch/cache paths where allowed. If a required path must remain on the system drive or no compatible SSD exists, explain the concrete restriction and await the user's explicit fallback approval. Preserve OS-managed profile and credential paths; do not junction or move them wholesale.

## 3. Provisioning blueprint

1. Ask Permission Asker to confirm target app/version, authorized account, approved storage, exact eligible paths, supported updater, access changes and rollback. Inspect the actual host first.
2. Use Settings > Accounts or approved administrative account creation. Keep authentication interactive unless a legitimate OS-supported secure-launch mechanism has been separately approved. Do not change Secondary Logon startup policy without a demonstrated requirement and approval.
3. Verify NTFS and available space. Create dedicated clone directories with appropriate inherited OS ACLs. Grant only the cloned standard user the access actually required; app binaries may be read-and-execute if the vendor permits. Review all actual effective ACLs, including hidden child folders, and preserve known OS-managed ACLs. Do not broadly reset permissions.
4. Use a trusted approved memory adapter or physically separate project-only store; do not grant a clone Modify on the full shared memory vault. Keep passwords, DPAPI/master keys, user profile, auth state and other accounts' files private.
5. Create a distinct named shortcut using the actual desktop location from `[Environment]::GetFolderPath('Desktop')`. Use a verified signed/approved launcher under the host's existing execution policy. Never force execution-policy bypass. Verify launch target and privileges.
6. Capture a private baseline and approved rollback plan. Keep controlled recovery backups for no more than 180 days and purge earlier on authorized erasure.

## 4. Native launch and credential verification

For a supported Win32 application, `CreateProcessWithLogonW` can load a specified user's profile with LOGON_WITH_PROFILE. A null environment lets Windows construct an environment from that user's profile; actual desktop access and application behavior depend on Windows session and supported app packaging. The API requires credentials, which must be handled by an authorized trusted launcher with no plaintext storage, command-line secrets or logging. Verify success/error, close process handles and use vendor-supported startup where possible. Do not assume this works for Store/MSIX apps.

DPAPI-protected PowerShell credential export may be readable only by the same Windows user on the same machine in supported contexts; prefer interactive authentication or organization-approved credential storage. Do not use saved credentials to bypass authorization prompts. Never place credential material in a shared directory, source repo, skill or recovery backup. Confirm each login in a benign authorized test and report any limitation.

## 5. Pre-launch sync and update parity

Prefer official updater and supported installation. When an authorized Win32 portable copy is appropriate, check upstream version and trusted signature/hash. Verify app and helper processes are idle with real process/session evidence, not just an unlocked single file. Stage binary-only copy into a fresh private directory (robocopy without destructive mirroring), inspect exact manifest, verify integrity, and activate with a supported atomic replacement or checked rollback. Capture a private checkpoint. Preserve the clone's unique rules and plugins, hold conflicts, merge only approved preference leaf keys and never overwrite account state, security/approval settings or scheduled jobs.

## 6. Repair and rollback

If an existing customized path is broken, stop affected actions, verify actual version, default supported paths, exact backup and whether the app is running. Preserve known-good and clone-local files. Use Microsoft/vendor-supported recovery or reinstall the supported app into a verified standard profile, restoring only authorized data after preview. Do not move or delete entire profiles or change registry values blindly. Verify both sessions, version, eligible storage, independent scopes, permissions and rollback after recovery.

Primary references: [Microsoft profile relocation limitations](https://learn.microsoft.com/en-us/troubleshoot/windows-client/shell-experience/apps-not-start-without-user-profile-programdata), [CreateProcessWithLogonW](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-createprocesswithlogonw), [PowerShell execution policies](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies).

---

## 7. Windows visual identity and observed engineering lessons

- Use the actual redirected Desktop location (the existing GetFolderPath method) and resolved Start Menu destination. Generate a multi-frame ICO from a trusted PNG/approved icon using an available trusted local image tool or .NET drawing facilities; include 16, 24, 32, 48, 64, 128 and 256 px frames where supported. Inspect the badge in Explorer, Start and the taskbar. Store the external ICO in the private clone Icons folder, set the shortcut's IconLocation and confirm the actual target and owner.
- Distinct app grouping may depend on a vendor-supported AppUserModelID or package identity. Windows AppUserModelID/relaunch properties and WM_GETICON are diagnostic concepts; do not patch another process, impersonate its package, or force live window properties as a default. Verify pinning/grouping and runtime icon independently; if the vendor does not support custom runtime branding, report that limitation rather than modifying binaries or vendor resources.
- The supplied Antigravity report describes successful external shortcut and unpacked Electron runtime icon changes on the user's device. Replacing resources/app.asar.unpacked/icon.ico may leave the EXE Authenticode result unchanged but is not proof of package integrity or vendor support. Do not generalize it into an automatic post-update resource rewrite. Never hex-patch the signed EXE; preserve the full upstream package, native update behavior, and signature checks.
- The handover found cross-account process inspection may be restricted for non-admin shells; inaccessible process metadata is not proof of idleness. Combine supported process/session observations with application-aware lock checks; a lock probe alone is insufficient. Defer sync if status is unknown.
- The handover also reported native profile initialization/relocation and sealed launch techniques on one host. These are recorded as historical observations, not default procedures. Keep supported default Windows profiles and ProgramData, particularly for ChatGPT Desktop Store/MSIX installations; apply the approved secondary-storage fallback rule. Use normal visible standard users and interactive or separately approved credential handling. Never create placeholder profiles, bypass prompts, or use profile path editing as a universal solution.
- Validate authorized original/clone account separation, accessible data paths, legitimate OS prompts, signature/package integrity, independently distinguishable shortcuts and any supported live labels after cold restart and after a checked update. Do not presume that ChatGPT Desktop uses Electron or Antigravity's internal paths.


<a id="ac-macos"></a>

# macOS App Cloning Playbook (Apple Silicon & Intel)

Modular isolation, APFS zero-copy cloning, Keychain/user separation, and storage redirection playbook for macOS.

---

## 1. Phase 1 — macOS Storage I/O-Tier Audit

Enumerate local APFS volumes and physical NVMe/SSD drives before choosing a clone root:

```bash
diskutil list physical
system_profiler SPNVMeDataType SPStorageDataType | grep -E "Volume Name|Mount Point|Free|Capacity|Medium Type|Protocol|File System"
```

**Selection Rule:**
- If a fast secondary/external **APFS NVMe/Thunderbolt/USB4 SSD** volume is mounted (e.g., `/Volumes/FastSSD`) or explicitly specified by the user, place the clone root there (`/Volumes/<FastSSD>/AppClones/<CloneName>`).
- Verify the target volume is formatted **APFS** (supports copy-on-write `cp -c`, POSIX permissions, and symlinks — reject `exFAT`/`MS-DOS` for profiles/apps).
- If only the internal Apple Silicon NVMe SSD exists (no secondary drive mounted), explain that no secondary local drive is attached and confirm placing the clone under a clean dedicated directory/volume on the internal SSD (or a separate APFS volume in the same container).

---

## 2. Two-Tier macOS Isolation Architecture

Check Layer 3 (macOS Keychain) first (`inspect approved app keychain references through Keychain Access` — target labels only, never dump secrets!).

### Tier A — Standard Profile Isolation (Apps NOT Colliding on Login Keychain)
For Electron/Chromium/native apps that store session tokens strictly inside `--user-data-dir` or `$HOME`:
- Create a thin launcher `.app` bundle (`/Volumes/<SSD>/AppClones/<CloneName>/<CloneName>.app`) with its own `Info.plist` (`CFBundleIdentifier = com.local.clone.<slug>`, `LSMultipleInstancesProhibited = false`) and a shell entrypoint that sets:
  ```bash
  export HOME="$CLONE_ROOT/Home"
  export TMPDIR="$CLONE_ROOT/Temp/"
  export XDG_CONFIG_HOME="$CLONE_ROOT/Home/.config"
  export XDG_DATA_HOME="$CLONE_ROOT/Home/.local/share"
  export XDG_CACHE_HOME="$CLONE_ROOT/Cache"
  mkdir -p "$HOME/Downloads" "$TMPDIR" "$XDG_CACHE_HOME"
  ```
- Only if the vendor supports independent profiles, launch the verified approved app binary with `--user-data-dir="$CLONE_ROOT/UserData"`.

### Tier B — Full Keychain & Identity Isolation (AI Agent Apps & Unified OAuth Tokens)
Apps such as **Antigravity, ChatGPT Desktop, Claude Desktop, Cursor, and Electron OAuth apps** may use macOS **Keychain Services** (`SecItemAdd`/`SecItemCopyMatching`); inspect the actual version and authorized local packaging rather than assuming each app uses the same mechanism. Instances under one user may share the default keychain and collide; actual behavior must be verified.

**Two isolation paths on macOS:**
1. Use a standard named user through System Settings > Users & Groups and Fast User Switching, with independently verified account and Keychain. Keep password entry interactive and do not hide accounts. Prefer OS-managed home/keychain paths, supported app storage on secondary APFS SSD, and ask before necessary system-volume placement. Verify data-only sharing through an explicitly scoped memory adapter or dedicated project store.
2. Vendor-supported simultaneous profiles or a separate dedicated Keychain may help same-desktop use. Changing HOME or default-keychain output alone does not establish actual app identity isolation; applications may use system services tied to the Aqua session or shared keychain access. Do not change the primary user's default Keychain or pass passwords on command lines. Validate app-supported isolation and independent sign-ins using benign accounts; use Fast User Switching if unproven. Do not force same-desktop launch or bypass OS security.

Primary references: [Apple users and groups](https://support.apple.com/en-ph/guide/mac-help/mh15191/mac), [Apple Fast User Switching](https://support.apple.com/en-ph/guide/mac-help/mchlp2439/mac).

---

## 3. Update Parity Without Breaking Apple Code Signatures

> **CRITICAL macOS RULE:** Never modify files inside a signed `/Applications/<App>.app` bundle — doing so invalidates the Apple notarization / Hardened Runtime signature and breaks Keychain access entitlements!

Prefer an official signed bundle and native update. If the vendor supports a standalone copied bundle, first verify actual idle status (including helpers), signatures and version. APFS copy-on-write can reduce initial storage usage on the same volume. Stage into a fresh dedicated directory with `cp -cR` where supported; do not modify or delete an active bundle. Verify staged signature (e.g., `codesign --verify --deep --strict`), provenance, dependencies, and version before checked activation. Keep a bounded private recovery checkpoint and verify both logins after update. Cross-volume copy may need a full copy; no zero-space or signature guarantee.

---

## 4. 4-Path Redirection on macOS

Inside the clone launcher before exec:
- **Binaries:** `$CLONE_ROOT/App/<App>.app`
- **Profile & App Support:** supported app-specific data directory on the target SSD; custom HOME alone does not guarantee relocation of OS-managed paths or keychain.
- **Downloads:** `$CLONE_ROOT/Home/Downloads` (plus `--download-dir` / app download preference where supported)
- **Temp & Caches:** `TMPDIR="$CLONE_ROOT/Temp/"`, `XDG_CACHE_HOME="$CLONE_ROOT/Cache"`

---

## 5. External launcher identity and numbered icons (candidate, not device-verified)

Use the shared badge geometry on a trusted extracted or user-supplied icon, convert validated frames to ICNS with supported macOS tooling (iconutil, sizes appropriate to iconset conventions). Keep icons outside the vendor app bundle. Where supported, customize a separate user-owned launcher/app wrapper with its own legitimate bundle identifier, display name and external icon; preserve code signing, notarization and consent prompts. This wrapper icon does not prove that the launched vendor process uses the same Dock icon or grouping. Verify Finder, Dock, running window, keychain and actual account separately. Never modify an upstream signed bundle or clone its identity. An APFS copy-on-write clone may save storage only on a compatible volume; measure real space usage. Use an approved staged copy, not delete-and-replace of a live bundle. Keep original and cloned credential boundaries as described above.


<a id="ac-linux"></a>

# Linux App Cloning Playbook (Desktop & Workstation Distros)

Modular Linux isolation playbook using SSD I/O-tier detection, XDG/Temp/Downloads redirection, private D-Bus Secret Service isolation (`dbus-run-session` + `bwrap` / `firejail` / dedicated UID), and automatic upstream binary parity.

---

## 1. Phase 1 — Linux Storage I/O-Tier Audit

Rank local storage devices (`ROTA=0` SSD over `ROTA=1` HDD; `nvme` over `sata`/`usb`) and check mount options (`noexec`, filesystem type, free space):

```bash
lsblk -d -o NAME,ROTA,TRAN,SIZE,MODEL
findmnt -o TARGET,SOURCE,FSTYPE,OPTIONS,AVAIL -t ext4,btrfs,xfs,zfs,f2fs
```

**Selection Rule:**
- Pick a compatible user-specified non-system mount first, else the fastest mounted non-root **SSD** (`ROTA=0`, `TRAN=nvme` > `sata`, filesystem `ext4`/`btrfs`/`xfs`/`zfs` WITHOUT `noexec` or `nosuid` blocking binaries).
- If only `/` exists (single partition/disk), explain why no secondary drive is available and ask before placing clone storage under `/home/<user>/AppClones/<CloneName>` or `/var/lib/app-clones/`.

---

## 2. 3-Layer Isolation on Linux (Why `HOME` Alone Isn't Enough)

On Linux desktops (GNOME, KDE Plasma, Hyprland, Sway), apps like Antigravity, VS Code, Cursor, Chrome, and Electron OAuth clients store login tokens in the D-Bus **Secret Service API** (`org.freedesktop.secrets` via `gnome-keyring-daemon` or `kwalletd`), addressed by `DBUS_SESSION_BUS_ADDRESS`.
- If you only override `HOME` and `--user-data-dir`, both instances still connect to the **same `DBUS_SESSION_BUS_ADDRESS`** and may share or overwrite account state. Verify behavior.

### Preferred Architecture: Private `dbus-run-session` + Isolated `HOME`/`XDG_*` + `bwrap` (requires host support and actual verification)

Resolve the approved absolute clone root, vendor-supported binary and app profile dynamically. Treat path configuration as a plan, not a blindly executable launcher:

```text
HOME             = <CloneRoot>/Home (only if supported)
XDG_CONFIG_HOME  = <CloneRoot>/Home/.config
XDG_DATA_HOME    = <CloneRoot>/Home/.local/share
XDG_CACHE_HOME   = <CloneRoot>/Cache
XDG_STATE_HOME   = <CloneRoot>/Home/.local/state
TMPDIR/TEMP/TMP  = <CloneRoot>/Temp
XDG_RUNTIME_DIR  = verified private runtime (owner-only, 0700)
Downloads        = verified vendor setting or reviewed XDG preference
```

Before any mkdir, permission change, XDG configuration or launch, confirm the approved actual target, ownership, filesystem and no symlink escape. Preserve existing user-dirs.dirs, merge only approved download preferences without clobbering local entries, and use checked writes/rollback. Discover actual app flags rather than assuming --user-data-dir or --class. Probe whether the private D-Bus session, keyring backend and mount/PID/IPC namespace actually start under current restrictions. If missing or blocked, do not silently fall back to the host bus or claim isolation; defer or propose a supported separate user/session. No blanket chmod or disabling sandbox security.

### Hardened Variant (Strict Cross-Clone UID / Mount Namespace Firewall)
When stronger OS-enforced isolation is desired (preventing Clone V2 from reading Clone V3 or primary `$HOME` files):
- **Option 1 (bubblewrap / bwrap):** Use a documented, tested sandbox profile with read-only system components, isolated runtime/home and only approved project directories. Preserve managed security policy; review display/socket access and do not claim X11 or shared display access gives strict isolation.
- **Option 2 (Dedicated standard local UID):** Use supported user administration and a private home directory with least-privilege permissions. Use a scoped adapter or separate approved project store for shared data, never grant raw mixed-vault ACLs. Prefer separate graphical sessions; validate display access without weakening X11/Wayland controls.

---

## 3. Update Parity on Linux

Linux update parity depends on the installed package and supported runtime:
- **System Package / Flatpak Apps (`/usr/bin/...`, `/opt/...`):** Because upstream binaries are already root-owned read-only, clones executing the upstream binary directly (inside their isolated `HOME` + `dbus-run-session` + `bwrap` sandbox) **may inherit supported `apt`/`dnf`/`pacman`/`flatpak` updates**; verify app compatibility and actual data usage.
- **User-Local Self-Updating Apps (AppImage / `~/.local/opt/<App>`):** Use a pre-launch version check + `staged rsync into a fresh binary-only directory without delete` (or Btrfs/XFS reflink `cp -a --reflink=auto`) into `$CLONE_ROOT/App` when the clone is idle, keeping `$CLONE_ROOT/App` read-only (`chmod -R a-w`) to the clone process.

---

## 4. Clean Desktop Integration (`.desktop` Launcher)

Create `~/.local/share/applications/<clone-slug>.desktop` with a distinct `Name` and `StartupWMClass` and test whether the shell groups it independently (not guaranteed):

```ini
[Desktop Entry]
Type=Application
Name=<App Name> Clone
Comment=Isolated Clone on Fast SSD with Shared Memory & Auto-Update Parity
Exec=/mnt/fastssd/AppClones/<CloneName>/Scripts/launch.sh
Icon=/mnt/fastssd/AppClones/<CloneName>/Icons/badge.png
Terminal=false
StartupWMClass=<CloneName>
Categories=Development;
```

---

## 5. Desktop identification and safe update behavior (candidate, not device-verified)

Generate a private SVG or PNG badge using the shared visual identity method. Create a uniquely named, user-approved .desktop file with resolved Exec target/arguments and Icon pointing to the external generated icon. Use StartupWMClass or a Wayland application ID only when actually supported, matching the real window identifier; verify grouping and icon appearance on the target compositor. Never overwrite upstream resource icons or impersonate another app ID. If runtime labeling is unsupported, keep distinct launcher names and use appropriate separate sessions. Re-check desktop integration after updates. Shared read-only distro packages may inherit official updates, but still verify compatibility, version and independent sessions. Treat private D-Bus/keyring setup and namespace isolation as candidates until verified; never expose a full memory vault or grant broad display access solely for convenience.

## 6. Linux sandbox qualification (1.1.2)

Real disposable test: two Bubblewrap user/PID/IPC/mount namespaces bound only their own synthetic profiles and one approved synthetic project folder, with read-only system paths. Both subprocesses wrote separate XDG config/data/cache/state/temp fixtures and shared project markers without seeing the unrelated fixture store. A negative-control same-owner HOME override could still read its sibling fixture. This confirms scoped mount visibility for the test boundary, not OS credential separation. Private D-Bus and network namespace probes were blocked by host restrictions; no keyring, compositor, Qt/Electron/native app, package manager or physical storage was exercised. Never strip restrictions or switch to the host keyring to make a failed probe pass. Rerun actual per-target capabilities and six verification gates before provisioning.


<a id="ac-chromeos-and-other"></a>

# ChromeOS & BSD / Other POSIX App Cloning Playbook

Modular isolation, storage-redirection, and update-parity procedures for **ChromeOS (Crostini Linux, Web/PWA, ARCVM Android)** and **FreeBSD / OpenBSD / Other POSIX** systems.

---

## 1. ChromeOS Playbook

ChromeOS spans three distinct app runtimes; detect which runtime hosts the target app before choosing the isolation strategy:

### Runtime A — Crostini Linux Desktop Apps (Antigravity, VS Code, Cursor, Electron, CLI Agents)
1. **Storage Audit & `noexec` Gate (Critical on ChromeOS!):**
   ```bash
   df -h
   mount | grep -E "chromeos|removable|crostini"
   ```
   - **Check removable SSD / SD storage first** (`/mnt/chromeos/removable/<FastSSD>`): On ChromeOS, `/mnt/chromeos/removable/*` is exposed via `9p`/FUSE and frequently mounts **`noexec`** and **without POSIX symlink/chmod support**!
   - **Actionable Rule:** Inspect mount flags first. After approval, test executable and symlink capability only inside a new disposable directory, then clean up the test files.
     - If executable + symlinks work: place the full clone root on the removable fast SSD.
     - If `noexec` or no-symlink FUSE blocks binaries/profiles: **route large data, Downloads, Workspaces, and authorized project-only data onto the removable SSD if it satisfies private-storage controls** while keeping the tiny executable launcher/runtime sockets inside Crostini's NVMe/SSD container — and **explain this exact ChromeOS FUSE constraint to the user before placing runtime files on Crostini's primary container storage!**
2. **Isolation & Update Parity:**
   - Use the supported Linux `HOME` + `XDG_*` + `TMPDIR` + `XDG_DOWNLOAD_DIR` + private `dbus-run-session` pattern from [linux.md](#ac-linux).
   - Shared supported `apt`/Flatpak binaries may inherit official updates; verify actual package runtime, compatibility and independent sessions.
   - Register a distinct `~/.local/share/applications/<clone>.desktop` file (ChromeOS Launcher automatically surfaces Crostini `.desktop` entries!).

### Runtime B — Android Apps Inside ChromeOS (ARCVM)
- Native ChromeOS ARCVM enforces Android UID isolation. Use a supported and policy-permitted Android work profile only where available (or open-source work-profile managers such as Shelter / Insular where supported by device policy) to run a second completely isolated login instance.
- Use supported Play Store updates and verify each profile. Do not bypass device management or sideload untrusted APKs.
- *Limitation:* Android sandbox boundaries prevent arbitrary cross-profile hidden memory-folder mounting unless both profiles access a user-granted shared storage folder (`/mnt/chromeos/MyFiles/...`). Disclose this cleanly.

### Runtime C — Web Apps / PWAs (ChatGPT Web, Claude Web, Gemini Web)
- Use ChromeOS secondary **Chrome Browser Profiles** (or dedicated `--user-data-dir` Linux Chrome instances inside Crostini) with separate Google/SaaS sign-in sessions and isolated download directories configured per profile.

---

## 2. FreeBSD / OpenBSD / Other POSIX Playbook

### Storage Discovery & ZFS Zero-Copy Advantage
```sh
# FreeBSD
geom disk list | grep -E "Name:|Mediasize:|rotationrate:|descr:"
zpool list; zfs list

# OpenBSD
sysctl hw.disknames; df -h
```
- **ZFS Superpower (FreeBSD / OpenZFS):** If a secondary SSD ZFS pool exists (e.g., `fastpool`), create an isolated dataset per clone (`zfs create fastpool/clones/<CloneName>`) with native quotas, native snapshots for approved recovery. Verify snapshot scope, retention and rollback impact; never perform destructive rollback without preview, approval and preservation of unrelated data.
- Place `Home/`, `Downloads/`, `Temp/`, `Cache/`, and `App/` directly inside the clone dataset on the secondary SSD pool.

### Credential & Process Isolation
- Create a dedicated non-login UID (`pw useradd` on FreeBSD / `useradd` on OpenBSD) with home directory on the secondary SSD dataset and `chmod 0700`.
- Use supported standard account/session launch with appropriately restricted privileges. Do not grant sudo/doas to writable launcher scripts or disable authentication.
- Use an owner-bound scope-checking adapter or separate approved project-only store. Grant only verified access to that store, never a mixed-scope vault.
- Keep upstream binaries read-only from `pkg`/`ports` (automatic update parity on `pkg upgrade`) or pre-launch `staged rsync into a fresh directory without delete` for user-space binaries.

---

## 3. Visual identity and portability checks (candidate, not device-verified)

Use supported Crostini Linux launcher integration or BSD desktop-entry mechanisms with external PNG/SVG badges and distinct names. ChromeOS native apps, Android app profiles, managed devices, and Linux container apps have different identity and launch boundaries; do not assume host taskbar control or Android cloning support. On BSD verify the actual desktop environment and app packaging before using distinct launcher or grouping metadata. Check external storage execution and filesystem support before provisioning, retain private session/credential boundaries, and use supported updates. Report unsupported runtime branding separately; no changes to protected package assets.


<a id="ac-ai-agent-apps-catalog"></a>

# AI Agent & Desktop Apps — Inheritance vs. Isolation Catalog

Illustrative file-level audit hints for what may be authorized to inherit/share (Persistent Memory, Skills, Rules, Plugins, Global Settings, Binaries) vs. what must remain strictly isolated (Login Credentials, OAuth Sessions, Locks, Caches, Downloads, Temp) for major AI agent apps and generic desktop apps.

---

## 1. Universal Inheritance vs. Isolation Contract

Before syncing ANY file from Original → Clone, classify it into one of three buckets:

| Bucket | Action on Every Launch | Examples |
| :--- | :--- | :--- |
| **A. Approved project-only data** | Verified same-owner scope through a trusted adapter or separate project-only store | Shared local project scope only; private account, organization, history and credential state remain isolated |
| **B. Approved inheritance** | Staged reviewed manifest or exact safe leaf preference merge while idle | Approved non-secret rules, skills, plugin packages and UI preferences; preserve all local entries and hold conflicts |
| **C. Strictly Isolated (NEVER Sync/Overwrite)** | Private per-clone; **never** touched by sync scripts | OS Credential Manager / Keychain / Secret Service tokens, DPAPI `Protect/`, browser cookies, `Local State`, `Network/`, `plugin-secrets.json`, `credential-user-scope`, `remote_plugin_sync_state.json`, `installation_id`, lockfiles, scheduled cron `sidecars`, `remoteControlHostname`, Downloads, `TEMP`/`TMP` |

---

## 2. Per-App Inheritance & Isolation Maps

These are supplied discovery hints, not verified current vendor filesystem contracts. Inspect the installed release and consult current vendor documentation before acting; never enumerate or print secret values.

### A. Google Antigravity (Desktop App / Hub)
- **Layer 3 Credential Store (MUST ISOLATE):**
  - Windows Credential Manager: `gemini:antigravity-unified` and `antigravity.plugins:*`
  - macOS Keychain / Linux `org.freedesktop.secrets`: equivalent unified session & plugin OAuth entries
  - Profile auth/session files: `AppData\Roaming\Antigravity\credential-user-scope`, `plugin-secrets.json`, `Local State`, `Network\`, `.gemini\antigravity-unified-session`, `.gemini\antigravity\installation_id`, `.gemini\config\remote_plugin_sync_state.json`
- **Eligible Knowledge & Behavior (approved only):**
  - **Persistent Memory Vault:** Share only an explicitly authorized project scope through an owner-bound adapter; no broad raw-vault ACLs.
  - **Rules & Skills:** Compare reviewed `~/.gemini/config/rules/` and `~/.gemini/config/skills/` manifests and sync approved changes only; preserve local additions.
  - **Plugins:** Review package manifests and integrity, install approved non-secret packages via supported mechanism. Do not copy an entire plugin registry, credentials or activation state.
  - **Global Settings (Retroactive):** Review exact UI preference leaf keys only; permissionPreset, autoExecutionPolicy, browser controls, sandbox, remote controls and schedules stay clone-local and unchanged.
  - **MCP Definitions:** Review and explicitly approve each non-secret server definition in `mcp_config.json` (never copy inline API keys; configure approved credentials separately in the target account through a supported secret store).
- **Binary Update Parity:** Compare `<MainApp>/version` vs. `<CloneApp>/version` and use the supported updater or verified staged copy while idle.

### B. Claude Desktop
- **Layer 3 Credential Store (MUST ISOLATE):**
  - OS Credential Manager / Keychain / Secret Service session cookies + Electron `userData` (`%APPDATA%\Claude` / `~/Library/Application Support/Claude` / `~/.config/Claude`) including `Network/Cookies`, `Local Storage`, `IndexedDB`.
- **Eligible Knowledge & Behavior (approved only):**
  - **MCP Servers, Local Skills & Shared Memory MCP:** Review and explicitly approve each non-secret server definition in `claude_desktop_config.json` before installing it (pointing local filesystem/memory MCP servers at the approved scoped Persistent Memory folder!) and share local Claude skills/extensions directories where present.
  - **Global UI/App Preferences:** Merge only explicitly allowlisted ordinary UI leaf keys while leaving `cookies`, `session`, and `Cache` strictly isolated.
- **Cloud-Memory Honesty Clause:** Claude's remote account-level cloud memory/projects live on Anthropic's servers per signed-in account and cannot be merged locally; any approved same-owner project continuity requires a verified scoped local adapter; private remote data stays separate.

### C. ChatGPT Desktop / OpenAI Codex Desktop
- **Layer 3 Credential Store (MUST ISOLATE):**
  - Windows Credential Manager / macOS Keychain / Linux keyring OAuth tokens, MSIX/Electron `Local State`, `Network/Cookies`, `Session Storage`, and `~/.codex/auth.json`.
- **Eligible Knowledge & Behavior (approved only):**
  - **Shared Skills, Rules & Instructions:** Review approved `~/.codex/skills/`, `~/.agents/skills/`, and UI preference changes; preserve approval mode, sandbox and MCP server definitions, exclude auth.json and account tokens.
  - **Persistent Memory Vault:** Use verified same-owner scoped project access only; keep private ledgers and remote account memory separate.
- **Cloud-Memory Honesty Clause:** OpenAI's server-side ChatGPT Memory is bound to each remote OpenAI account; only authorized same-owner project context and reviewed skills may be shared through a scoped adapter.

### D. Cursor / VS Code / Windsurf (Electron AI IDEs)
- **Layer 3 Credential Store (MUST ISOLATE):**
  - OS Keyring / `safeStorage` DPAPI keys + `state.vscdb` auth tokens + `--user-data-dir` (`Cookies`, `Local State`, `CachedData`).
- **Eligible Knowledge & Behavior (approved only):**
  - **Extensions / Plugins:** Install approved extensions from verified sources or stage a reviewed non-secret manifest, only where supported.
  - **Global Settings, Keybindings, Snippets & Rules:** Review exact preference leaf keys in User/settings.json; review executable keybindings, snippets and rules individually before syncing. Preserve local differences and credentials. Shared memory requires same-owner scope-bound adapter.
- **Downloads & Temp:** Route `TEMP`/`TMP`, extension caches, and workspace storage onto the chosen non-system SSD.

### E. Gemini CLI / Perplexity Desktop / Generic Electron & Native Apps
- **Gemini CLI:** Share reviewed `~/.gemini/skills/`, `GEMINI.md` rules, and explicitly approved Persistent Memory scopes; isolate `~/.gemini/oauth_creds.json` and OS keyring per clone user/profile.
- **Perplexity Desktop:** Isolate `.perplexity/profiles/` auth & OS keyring; review local model selection and endpoint settings separately; changing endpoints may expose data and requires explicit scope approval. Verify actual app schema.
- **Generic Electron / Chromium Apps (Slack, Discord, Notion, Obsidian, Postman, Telegram, etc.):**
  - **Isolate:** Supported independently authenticated OS user/profile, verified keyring and app-specific data path, with `Downloads` + `TEMP`/`TMP` + `Cache` on the chosen fast SSD.
  - **Inherit:** Verified upstream binaries using supported updater and any user-requested shared theme/plugin/extension folders (never cookies/tokens).

---

## 3. Safe Surgical Preference Merge

The optional pure helper `scripts/preferences.py` accepts reviewed source and destination JSON objects plus an explicit set of approved ordinary preference keys. It returns a proposed object and performs no file I/O. It uses a narrow known UI preference allowlist; verify actual app schema and types before invoking it. No account fields, permissions, sandbox, plugin registry, schedules, auth or MCP definitions are copied. Preserve destination values and additions, even when a source field is missing. Unknown keys require a separately reviewed vendor-specific adapter; do not broaden the helper to whole nested blocks.

```python
from preferences import merge_preferences
proposal = merge_preferences(source_config, clone_config, {"theme"})
```

Validate and preview the diff without exposing private values, verify app idle and exact base revision, capture a private checkpoint, apply the approved diff with an atomic or provider-guarded write, and verify readback. No blind mirroring, recursive deletion, or overwriting clone-local files. Preserve the destination’s existing security settings and schedules; review plugin code and approved configuration separately. Keep restoration backups only within the private 180-day retention policy and respect earlier erasure.

---

## 4. Antigravity reference blueprint and Windows verification record

**Evidence status (2026-12-28): VERIFIED — user-confirmed on the user's Windows device.** The user confirmed both cloned Antigravity and ChatGPT Desktop worked, and explicitly accepted Antigravity's successful implementation report. Record successful clone outcomes for these two applications on that device. Antigravity's supplied v1.1.0 report describes its local engineering workflow, including numbered icons, independent sessions, secondary storage and pre-launch updating. No exact Windows/application versions, raw test logs, timestamps for each gate, or detailed ChatGPT Desktop per-feature measurements were supplied. This is not an independent replay of the live tests and does not establish that every technique is vendor-supported or applies to other hosts. Treat every other OS, app and build as open for testing.

| Case | Status | Scope |
| --- | --- | --- |
| Antigravity clone | Verified — user-confirmed device success | Windows, supplied Antigravity report; individual gate logs not supplied |
| ChatGPT Desktop clone | Verified — user-confirmed device success | Windows, user confirmation; packaging/version and individual gate details not supplied |
| Other apps, builds and devices | Open | Run actual target-specific checks |
| macOS, Linux, ChromeOS, BSD/POSIX | Open | Candidate methods only; no device verification |

### A. Why the reported alternatives failed

The report identified the limitations of relying on user-data-directory or environment overrides alone when a unified OAuth credential store is involved. It also reported third-party sandbox/keyring read-through and GPU/helper-process compatibility problems, and executable icon patching that broke the signature. These observations concern the tested configuration; do not generalize to all sandbox products or versions. Retain the useful architecture: verified OS-supported identity isolation, compatible secondary SSD placement, checked idle update, external numbered launcher identity and legitimate authentication. Keep the existing framework boundaries on scoped memory, permissions, supported profiles and licensed use.

### B. Parameterized layout

The dedicated clone root is a data/launcher layout, not a replacement OS profile. Select only eligible application paths. OS-owned profile, credential stores and required runtime paths remain in supported locations.

```text
<FastDrive>/<CloneName>/
  App/           # optional authorized staged portable binaries
  Icons/         # private original and numbered icon masters
  Scripts/       # reviewed setup, launch, badge, shared-project access, rollback
  Config/        # approved app configuration only; no raw credentials
  Downloads/    # eligible redirected app downloads
  Scratch/      # eligible temporary/cache paths
  Workspaces/   # clone-local or explicitly approved project roots
```

Native credentials remain in the verified authorized OS account or vendor-supported storage; no credential files in the portable layout, skill, repository, shared folders or history. One scoped memory adapter or separate project-only store replaces broad raw-vault access.

### C. Six-stage reusable implementation

1. Discover hardware, eligible filesystems, app/version, account and process/helper architecture, actual OS vault mechanism (labels only locally when authorized), and current supported update model. Honor confirmed compatible non-system drive override, otherwise fastest compatible secondary storage. Ask before system-drive exceptions.
2. Design independent supported profiles/accounts and eligible four-path storage, then confirm setup/rollback with Permission Asker. Keep visible standard accounts and mandatory OS paths; never assume ProfileImagePath relocation works for packaged apps.
3. Review effective ACLs including hidden files, apply minimum access to dedicated roots, keep clone-only files and secret identity separate, and approve access only to project-scoped memory. Do not copy security/approval modes or schedules. Keep snapshot scope and 180-day expiry under Persistent Memory.
4. Allocate stable clone number and deterministic external icon. Render frames and test shortcut, grouping and running surface separately. Use vendor-supported identity metadata only; keep vendor binaries and resources intact.
5. Use supported launcher/authentication. When idle, verify upstream identity and manifest, stage eligible binary-only updates, compare approved rules/skills/plugins and merge only approved ordinary UI leaf preferences via the existing helper. Preserve conflicts and unique local files, remote control state, schedules and credentials. If process/lock evidence is incomplete, defer. Revalidate external launcher icons, launch and verify real sessions.
6. Run the existing six verification gates and visual surface checks. Capture sanitized outcome, OS/app version, evidence source, remaining unsupported features, rollback status and next test. Use benign accounts/synthetic data when possible. Never infer host verification from a skill QA pass.

### D. Open test matrix and failure handling

For every new target test separately: same desktop with two authorized sessions, cold restart, approved scoped inheritance and denied unrelated memory, readback of unchanged permission/security/account/schedule state, storage placement and approved exceptions, update integrity and rollback, shortcut and supported live identity in light/dark themes, and supported uninstall retaining other clone/shared data. If a gate is unobserved, mark it unverified; if failed, preserve evidence and roll back only with approved scope. Native vendor memory remains account-scoped. Never export private host details.

### E. Cross-platform simulation qualification (1.1.2)

Twenty policy-reference cases cover Windows Win32/MSIX, macOS signed bundles, Linux AppImage/Flatpak/native/Electron, ChromeOS Crostini/ARCVM/managed constraints, and BSD/POSIX ZFS/native/separate-UID scenarios using assumed fixture capabilities. Eight synthetic workloads named Antigravity, ChatGPT Desktop, Claude Desktop, Cursor, VS Code, Codex CLI, Gemini CLI and generic Electron/native exercise varied approved UI preference sets, isolated identity markers, local rule preservation, cloud-account marker preservation and staged toy binary activation. These are model fixtures, not a reproduction of each app's actual configuration schema. Six fault-injection tests exercise unapproved, running, stale, corrupt, pre-activation and post-activation rollback paths. Linux mount tests and external PNG/ICO encoding ran directly in the sandbox; D-Bus and network namespace probing were blocked. All other native OS and application targets remain open; no new real-device verified clone result is inferred.


<a id="ac-agent-platforms"></a>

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
