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

```bash
#!/usr/bin/env bash
set -euo pipefail

CLONE_ROOT="/mnt/fastssd/AppClones/<CloneName>"
export HOME="$CLONE_ROOT/Home"
export XDG_CONFIG_HOME="$HOME/.config"
export XDG_DATA_HOME="$HOME/.local/share"
export XDG_CACHE_HOME="$CLONE_ROOT/Cache"
export XDG_STATE_HOME="$HOME/.local/state"
export TMPDIR="$CLONE_ROOT/Temp"
export TEMP="$TMPDIR"
export TMP="$TMPDIR"
export XDG_RUNTIME_DIR="$CLONE_ROOT/Runtime"

mkdir -p "$HOME/Downloads" "$XDG_CONFIG_HOME" "$XDG_DATA_HOME" "$XDG_CACHE_HOME" \
         "$XDG_STATE_HOME" "$TMPDIR" "$XDG_RUNTIME_DIR"
chmod 0700 "$XDG_RUNTIME_DIR"

# Redirect XDG Downloads explicitly onto the chosen fast SSD
cat > "$XDG_CONFIG_HOME/user-dirs.dirs" <<EOF
XDG_DOWNLOAD_DIR="$HOME/Downloads"
XDG_DOCUMENTS_DIR="$HOME/Documents"
EOF

# Run pre-launch binary + rules/skills/plugins/settings inheritance sync here
# ...

# Illustrative approved launcher: first verify private runtime/keyring and approved binary and profile paths.
# A private D-Bus bus alone is not a full security boundary.
exec dbus-run-session -- bash -c '
  gnome-keyring-daemon --start --components=secrets --daemonize >/dev/null
  exec "$1" --user-data-dir="$2" --class="$3"
' _ "$CLONE_APP_BIN" "$XDG_CONFIG_HOME/<AppName>" "<CloneName>"
```

### Hardened Variant (Strict Cross-Clone UID / Mount Namespace Firewall)
When stronger OS-enforced isolation is desired (preventing Clone V2 from reading Clone V3 or primary `$HOME` files):
- **Option 1 (bubblewrap / bwrap):** Use a documented, tested sandbox profile with read-only system components, isolated runtime/home and only approved project directories. Preserve managed security policy; review display/socket access and do not claim X11 or shared display access gives strict isolation.
- **Option 2 (Dedicated standard local UID):** Use supported user administration and a private home directory with least-privilege permissions. Use a scoped adapter or separate approved project store for shared data, never grant raw mixed-vault ACLs. Prefer separate graphical sessions; validate display access without weakening X11/Wayland controls.

---

## 3. Update Parity on Linux

Linux makes update parity clean and near-zero-cost:
- **System Package / Flatpak Apps (`/usr/bin/...`, `/opt/...`):** Because upstream binaries are already root-owned read-only, clones executing the upstream binary directly (inside their isolated `HOME` + `dbus-run-session` + `bwrap` sandbox) **may inherit supported `apt`/`dnf`/`pacman`/`flatpak` update immediately** with zero duplication!
- **User-Local Self-Updating Apps (AppImage / `~/.local/opt/<App>`):** Use a pre-launch version check + `staged rsync into a fresh binary-only directory without delete` (or Btrfs/XFS reflink `cp -a --reflink=auto`) into `$CLONE_ROOT/App` when the clone is idle, keeping `$CLONE_ROOT/App` read-only (`chmod -R a-w`) to the clone process.

---

## 4. Clean Desktop Integration (`.desktop` Launcher)

Create `~/.local/share/applications/<clone-slug>.desktop` with a distinct `Name` and `StartupWMClass` so the clone gets its own taskbar/dock icon separate from the original app:

```ini
[Desktop Entry]
Type=Application
Name=<App Name> Clone
Comment=Isolated Clone on Fast SSD with Shared Memory & Auto-Update Parity
Exec=/mnt/fastssd/AppClones/<CloneName>/Scripts/launch.sh
Icon=/mnt/fastssd/AppClones/<CloneName>/App/icon.png
Terminal=false
StartupWMClass=<CloneName>
Categories=Development;
```

---

## 5. Desktop identification and safe update behavior (candidate, not device-verified)

Generate a private SVG or PNG badge using the shared visual identity method. Create a uniquely named, user-approved .desktop file with resolved Exec target/arguments and Icon pointing to the external generated icon. Use StartupWMClass or a Wayland application ID only when actually supported, matching the real window identifier; verify grouping and icon appearance on the target compositor. Never overwrite upstream resource icons or impersonate another app ID. If runtime labeling is unsupported, keep distinct launcher names and use appropriate separate sessions. Re-check desktop integration after updates. Shared read-only distro packages may inherit official updates, but still verify compatibility, version and independent sessions. Treat private D-Bus/keyring setup and namespace isolation as candidates until verified; never expose a full memory vault or grant broad display access solely for convenience.
