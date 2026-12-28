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
