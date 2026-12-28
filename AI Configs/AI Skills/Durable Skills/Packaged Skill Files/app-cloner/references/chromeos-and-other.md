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
   - Use the supported Linux `HOME` + `XDG_*` + `TMPDIR` + `XDG_DOWNLOAD_DIR` + private `dbus-run-session` pattern from [linux.md](./linux.md).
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
