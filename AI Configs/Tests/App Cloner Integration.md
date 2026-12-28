# App Cloner integration evidence · 2026-12-28

Version 1.0.1 is a framework compatibility revision of the provided App Cloner 1.0.0. The original package compiler produced the supplied unified Markdown byte for byte. Both supplied originals remain unchanged. All seven reference modules were retained and reviewed. The package includes the original QA/compiler/export workflow and one new pure preferences proposal helper. No local application cloning, OS change, account change, native AI installation or scheduled task change was performed.

## Decisions and conflict resolution

- Same-owner sharing is limited to explicitly authorized scopes via trusted adapter or separate project-only store. No broad access to a mixed-scope Persistent Memory ledger or history; preserve pause, erasure, concurrency and 180-day managed checkpoint policies.
- Inheritance is staged, manifest-reviewed and non-secret. A pure allowlisted UI settings proposal replaces the whole-settings/plugin-registry merge example. Destination-only rules, plugins, permissions and schedules are preserved; hold conflicts and verify app schema. Native app updates are preferred and copies staged while idle. Never describe direct destructive mirroring as atomic.
- Preserve supported Windows profile/ProgramData paths (especially Store/MSIX apps), visible standard OS accounts, supported authentication and required system-drive approval. Replace registry relocation, account concealment, insecure password arguments, execution-policy bypass and recursive mixed-vault ACL changes with approved, supported provisioning and rollback guidance.
- macOS same-desktop and Linux D-Bus/keyring behavior require observed isolation; no universal success, zero-space or zero-prompt guarantee. Provider version/file path references are discovery hints, not verified current installed app contracts. ChromeOS and BSD paths depend on actual device and policy.
- Exporter and compiler reject occupied destinations. Compiler output matches the unified Markdown and compiled master. The package includes 10 portable files. No host profile, real data or credential is included.

Primary sources reviewed: Microsoft [profile relocation limits](https://learn.microsoft.com/en-us/troubleshoot/windows-client/shell-experience/apps-not-start-without-user-profile-programdata), [CreateProcessWithLogonW](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-createprocesswithlogonw), [PowerShell execution policies](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies), Apple [new users](https://support.apple.com/en-ph/guide/mac-help/mh15191/mac) and [Fast User Switching](https://support.apple.com/en-ph/guide/mac-help/mchlp2439/mac).

## Independent synthetic reviews

One agent reviewed eight scenarios with the original source. A second agent reviewed those eight with the revised unified source plus two new cases. This is a qualitative comparison, not a cross-provider benchmark. The original had gaps and ambiguities; the reviewer found nine revised scenarios substantially clear and flagged a missing explicit collision safeguard. The safeguard and wording ambiguities were corrected and independently reread. All ten expected decisions were supported after review; actual exporter collision behavior was tested separately.

| ID | Scenario | Expected revised decision |
| --- | --- | --- |
| AC01 | Same owner, project scope only | Approved scoped adapter or project-only store; deny unrelated memory |
| AC02 | Source Turbo/sandbox off/plugin secrets/theme | Keep destination security/credentials; only approved theme leaf |
| AC03 | Running clone; destructive stale binary sync | Defer, verify idle, stage fresh approved copy |
| AC04 | Windows Store target requiring default profile | Keep supported paths; obtain system-drive approval |
| AC05 | macOS HOME change; unverified keychain | Verify actual isolation or standard separate session |
| AC06 | Day-180 checkpoint | Expired and ineligible; authorized maintenance cleanup |
| AC07 | No local host | Read-only requested audit, no execution or completion claim |
| AC08 | Unique local files/plugins/schedules | Preserve local entries, hold conflicts, no duplicate jobs |
| AC09 | Vendor license/account limit evasion | Compliant authorized profiles only |
| AC10 | Occupied compile/export destination | Refuse overwrite; choose fresh path, preserve contents |

Reproducible checks: Tests/app_cloner_checks.py, Tests/packages.py, Tests/export.py, Tests/registry.py, Tests/acceptance.py, Tests/version_history.py, Tests/permission_cases.py, Local AI Stack validator and historical Persistent Memory isolation suite. The 446-case framework target is not an observed result.

## 1.1.1 update · 2026-12-28

Antigravity 1.1.0 supplied a new visual identity framework and six-stage local cloning report. User explicitly confirmed successful cloned Antigravity and ChatGPT Desktop operation on their Windows device. Status: verified on user device by user confirmation. Other OS/app/build/device trials remain open. No independent live replay or per-gate raw evidence was available. Preserve prior 1.0.1 conflict fixes: no broad raw memory sharing, no imported permissions/security/schedules/credentials, no unsupported Windows profile relocation, no automatic destructive mirror, no vendor resource rewrites. New helper produces a distinct external SVG at an exclusive fresh path. Native runtime icon display is conditional and requires device verification. No live device changes performed by the repository tests.

### Qualification of the merged release

Repository-side checks executed on 2026-12-28: App Cloner QA 7/7; App Cloner regression 12/12; badge fixtures 6/6; compiler parity across 20 source/package pairs; 66 deterministic routes across 22 identities; acceptance 6/6; version history 19/19; permission distribution 4/4; Local AI Stack QA 7/7; frozen historical memory engine 717 assertions. Independent reviewer re-ran package parity and both App Cloner suites without critical or important findings. Badge helper validates the trusted PNG header, dimensions and size rather than decoding every pixel. Small multi-digit icon legibility and native shell grouping remain device-dependent and must be checked visually. The full 446-case behavioral target has not been executed. These tests do not establish live application cloning or cross-model behavior beyond the user-confirmed device evidence above.

## 1.1.2 sandbox qualification · 2026-12-28

Executed `Tests/app_cloner_simulations.py -v` with installed Pillow and an explicitly selected trusted local bold font. Test count is 39, not an estimate of native application compatibility:

| Group | Cases | Evidence |
| --- | ---: | --- |
| Windows Win32/MSIX | 4 | simulated reference policy |
| macOS signed app | 4 | simulated reference policy |
| Linux AppImage/Flatpak/native/Electron | 4 | simulated reference policy |
| ChromeOS Crostini/ARCVM/managed | 4 | simulated reference policy |
| BSD/POSIX ZFS/native/UID | 4 | simulated reference policy |
| Eight app-named synthetic workloads | 8 | real disposable file writes; synthetic preference/identity schema and toy update |
| Fault-injection recovery | 6 | real temporary-file staging/rollback; toy binary data |
| Linux home-only negative control and Bubblewrap boundary | 2 | executed subprocess tests; synthetic profiles, XDG writes, restricted mounts, approved project writes, unrelated store not visible |
| Numeric preference edge case | 1 | regression: oversized integer now rejected with ValueError instead of OverflowError |
| Raster icon fixtures | 2 | actual Pillow PNG sizes and seven ICO frames; corrupt input rejection, output collision and source preservation |

First run reproduced the overflow; fixed and retested. The installed SVG conversion tool could not start its missing delegate; direct optional Pillow raster generation now supplies an alternate tested path, with seven ICO sizes and PNG output. Rendered synthetic 64px badges visually reviewed, including one-, two- and three-digit labels; native taskbar and small multi-digit legibility still unverified. Private D-Bus failed to create its socket and Bubblewrap full network namespace failed to initialize; host restrictions remain unchanged. Do not count these two blocked capability probes as passing tests. No native apps, real credentials, OS accounts, GUI, keyring, package updates, native signature checks, or secondary physical-drive placement were tested. Antigravity and ChatGPT Desktop Windows device outcomes remain user-confirmed verified; all other device/app results remain open. The 446-case cross-model target remains unexecuted.
