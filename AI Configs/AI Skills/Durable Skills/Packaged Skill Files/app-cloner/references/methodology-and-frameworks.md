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
