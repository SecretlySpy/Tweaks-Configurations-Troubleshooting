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
