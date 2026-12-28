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
