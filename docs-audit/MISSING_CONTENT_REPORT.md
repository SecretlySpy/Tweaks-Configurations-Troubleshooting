# Missing content report

Audit date **2026-12-25**. Repository baseline **`24a5733c83f2`** on `main`. Branch **`docs-site-ux-audit`**.

Compared the deployed site routes (hosted URL intentionally omitted from repository documentation) with [the pinned repository tree](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/tree/24a5733c83f29bc592092acb320c776a712191cd). Site links below identify the deployed routes.

## Executive summary

1. The deployed sitemap contains **25 canonical guide routes**. Twenty publish transcripts and five publish review records. All 44 mapped source digests match the pinned Git blobs. The sitemap contains 41 reachable routes, and the 404 template was reviewed separately. No guide route was orphaned or duplicated.
2. Four root documents and two secondary app how-tos lack canonical pages. The Word and PDF editions of the router settings also lack a page under the existing private configuration boundary.
3. **Windows Power Option Guides** has 1,195 text sections but no rendered source figures. The PDF contains raster objects on 52 pages and substantial hyperlink structure absent from the web transcript.
4. Word numbering, table boundaries, inline hyperlinks, document hierarchy and some captions differ from the originals. Confirmed examples are listed below. The branch fixes the inverted driver images with CSS and repairs two n8n links truncated during extraction.
5. The remaining gaps include intentionally withheld operational text and configurations, two download-only power plans, and repairs that would change existing guide text or alt text.

## Scope and evidence

- **Stack.** Astro 7.4.13, Starlight 0.43.1, TypeScript and CSS. Astro renders the pages under a repository base path. The custom directory uses a generated JSON search index. Starlight uses Pagefind. GitHub Actions verifies and publishes `knowledge-base/dist` using `.github/workflows/technical-resources-pages.yml`. The workflow’s deployment job is gated to `main`.
- **Source inventory.** Git lists 79 files under the requested `Setups` paths and four root references. Of the `Setups` files, 44 appear in the site manifest and 35 remain secondary review sources. The tables account for all 83 files. The review read raw Git bytes and the site ledger, and checked PDF annotations and raster objects, Word XML numbering, tables and links, and representative original and migrated renderings.
- **Status.** `OK` means the mapped transcript or reference was found and this review recorded no specific omission. `Partial` means a mapped guide has a concrete fidelity gap or a missing operational transcript. `Missing` means a guide or reference is absent from public articles. Supporting assets are inventoried separately. The audit does not certify every line or layout detail in the 1,195-page PDF or the operational safety of a procedure.

## UX, UI and functionality

| Area | Issue | Fix applied or recommended | Priority |
| --- | --- | --- | --- |
| Navigation | Reading targets could be hidden on direct fragment entry, n8n lacked a narrow-screen contents list, and guide pages had no sequential category navigation. | Added collapsible contents, active anchors, reading-panel activation from the URL, category previous/next links, and Back to top. Category navigation follows existing placement order. | High |
| Search and categories | Queries required a literal substring. Filter state was lost on refresh, and separate platform/category tests could accept different placements of the same guide. | Added multi-term matching, paired platform/category filtering, shareable URL state, loading feedback, and metadata fallback. | High |
| Readability and code | Dense transcripts and small warning text obscured information. Plain code presentation provided little visual separation. | Improved measure, heading semantics and warning spacing. Added dual-theme syntax highlighting to supported short command sources and preserved copy output. Longer and mixed-format transcripts retain the scrollable text presentation. | Med |
| Accessibility and responsive layout | The narrow drawer had hidden focus targets. Search shortcut used a bare character. Some cards and the Starlight search control had visible label mismatches. | Added a focus-managed drawer, a visible close control, a modified search shortcut, skip-link focus, corrected accessible names and heading levels, and wider touch targets. | High |
| Performance | The site shipped unused font subsets and did not reserve dimensions for some guide images. The large power guide still sends about 3.56 MB of uncompressed HTML. | Limited bundled font stylesheets to Latin, reserved intrinsic image sizes, and enabled lazy loading. Reported the power guide payload for future work. | Med |
| Theme and printing | The custom pages forced dark mode and had no dedicated print layout. | Added System, Light and Dark preferences shared with Starlight, plus a print layout that expands source transcripts. | Med |
| Risk visibility | Important warnings and migration exceptions had low visual separation. | Strengthened existing warning and critical treatments through CSS. | High |
| Link and image quality | Six probed live destinations returned 404. Two other n8n links pointed to the wrong documentation. Driver images were vertically inverted. | Repaired four broken destinations and two mismatched n8n references. Corrected driver image orientation. Listed remaining link and caption gaps below. | High |

## Site guide inventory

| Deployed guide or review record | Disposition | Source files |
| --- | --- | ---: |
| Lazymux in Termux (`/guides/android/lazymux-in-termux/`) | Published | 1 |
| Tool-X in Termux (`/guides/android/tool-x-in-termux/`) | Review-only | 1 |
| Weeman Source Review (`/guides/android/weeman-source-review/`) | Blocked review record | 1 |
| Xiaomi Android Tweaks (`/guides/android/xiaomi-tweaks/`) | Published | 1 |
| Application Installation Commands (`/guides/linux/application-installation-commands/`) | Published | 1 |
| Run a Bash Script After Login (`/guides/linux/bash-script-after-login/`) | Published | 1 |
| Debian-Based Linux Tweaks (`/guides/linux/debian-performance-tweaks/`) | Published | 1 |
| Linux Troubleshooting (`/guides/linux/troubleshooting/`) | Published | 1 |
| n8n + Docker Compose (`/guides/shared/n8n-local-docker-compose/`) | Published | 1 |
| Software Troubleshooting and Configurations (`/guides/shared/software-troubleshooting-configurations/`) | Published | 2 |
| Stop Windows from Installing Drivers for Specific Devices (`/guides/windows/block-specific-driver-installation/`) | Published | 1 |
| Compact and Uncompact Windows (`/guides/windows/compact-and-uncompact/`) | Published | 2 |
| Change the Default Installation Directory (`/guides/windows/default-install-directory/`) | Published | 1 |
| Internet Download Manager Activation Source Review (`/guides/windows/idm-activation-source-review/`) | Blocked review record | 1 |
| Offline Insider Enroll (`/guides/windows/offline-insider-enroll/`) | Published | 1 |
| Windows Performance Suite (`/guides/windows/performance-suite/`) | Published | 12 |
| Windows Power Option Guides (`/guides/windows/power-option-guides/`) | Published | 1 |
| PowerShell and Command Prompt Commands (`/guides/windows/powershell-and-cmd-commands/`) | Published | 1 |
| Remote Tweak Bootstrap Review (`/guides/windows/remote-tweak-bootstrap-review/`) | Review-only | 1 |
| Restore Windows Services to Default Settings (`/guides/windows/restore-services-defaults/`) | Published | 1 |
| Windows Security-Off Bundle (`/guides/windows/security-off/`) | Published | 3 |
| Windows Security-On Bundle (`/guides/windows/security-on/`) | Published | 3 |
| Windows Troubleshooting and Tweak Guides (`/guides/windows/troubleshooting-and-tweaks/`) | Published | 2 |
| Windows Update Enable and Disable Controls (`/guides/windows/update-controls/`) | Published | 2 |
| Windows Activation Source Review (`/guides/windows/windows-activation-source-review/`) | Blocked review record | 1 |

## Source-to-site comparison

| Source file | Guide/section | Status | Notes |
| --- | --- | --- | --- |
| `AI Documentation Notes.md` | Module reference and AI framework architecture, controls and specialist catalog | Missing | No mapped guide. No AI framework category or route appeared in the deployed sitemap. |
| `CLI` | Terminal shortcuts and command quick reference | Missing | No mapped guide. The PowerShell/CMD and Linux command pages have separate source files. |
| `README.md` | Repository overview, navigation, risks and workflows | Missing | No mapped guide. Source Fidelity overlaps on safety and traceability, while the original repository workflows and directory navigation have no dedicated site page. |
| `Setups/OS Environment/Android/Packages and Tools in Termux/How to change Default Installation Directory.txt` | Change the Default Installation Directory (`/guides/windows/default-install-directory/`) | OK | Published as a Windows guide. The source is stored in the Android/Termux folder. |
| `Setups/OS Environment/Android/Packages and Tools in Termux/Lazymux in Termux.txt` | Lazymux in Termux (`/guides/android/lazymux-in-termux/`) | OK | Published text transcript and source ledger entry. |
| `Setups/OS Environment/Android/Packages and Tools in Termux/Tool-X in Termux.txt` | Tool-X in Termux (`/guides/android/tool-x-in-termux/`) | Partial | Review-only by the current publication policy. The review record identifies the file and withholds operational content. |
| `Setups/OS Environment/Android/Packages and Tools in Termux/Weeman in Termux.txt` | Weeman Source Review (`/guides/android/weeman-source-review/`) | Partial | Blocked by the current publication policy. The review record identifies the file and withholds operational content. |
| `Setups/OS Environment/Android/Tweaks for Android/Xiaomi.txt` | Xiaomi Android Tweaks (`/guides/android/xiaomi-tweaks/`) | OK | Published text transcript and source ledger entry. |
| `Setups/OS Environment/Linux/Troubleshooting and Tweak Guides for Linux (Debian Based)/Application Installation commands in Linux.txt` | Application Installation Commands (`/guides/linux/application-installation-commands/`) | OK | Published text transcript and source ledger entry. |
| `Setups/OS Environment/Linux/Troubleshooting and Tweak Guides for Linux (Debian Based)/How do you make a Bash script run automatically after login in Linux.txt` | Run a Bash Script After Login (`/guides/linux/bash-script-after-login/`) | OK | Published text transcript and source ledger entry. |
| `Setups/OS Environment/Linux/Troubleshooting and Tweak Guides for Linux (Debian Based)/Linux Tweaks.txt` | Debian-Based Linux Tweaks (`/guides/linux/debian-performance-tweaks/`) | OK | Published text transcript and source ledger entry. |
| `Setups/OS Environment/Linux/Troubleshooting and Tweak Guides for Linux (Debian Based)/Troubleshooting.txt` | Linux Troubleshooting (`/guides/linux/troubleshooting/`) | OK | Published text transcript and source ledger entry. |
| `Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Power Option Guides.pdf` | Windows Power Option Guides (`/guides/windows/power-option-guides/`) | Partial | All 1,195 page labels are present. Source inspection counted 81 raster placements across 52 PDF pages, 205 distinct URI targets and 1,488 internal link annotations. The live guide has zero rendered figures and 18 extracted reference entries. Print-layout hierarchy, figure placement and the clickable cross-reference structure are absent. |
| `Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Powershell and CMD Commands.docx` | PowerShell and Command Prompt Commands (`/guides/windows/powershell-and-cmd-commands/`) | Partial | The Word file has three native tables of 7, 2 and 2 rows. The recovered web tables have 7 and 3 rows including headers. Original table boundaries were collapsed or regrouped, while the plain-text transcript remains present. |
| `Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Stop Windows from installing drivers for specific devices.pdf` | Stop Windows from Installing Drivers for Specific Devices (`/guides/windows/block-specific-driver-installation/`) | Partial | Six raster placements include a repeated Group Policy view on PDF pages 4 and 6 and a publisher logo. Live captions identify the repeated view as Device Manager in one slot and the logo as a Windows notification. Other captions are also assigned to the wrong screen. Originals show upright artwork. The branch fixes orientation in CSS. Caption corrections require content edits. |
| `Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Troubleshooting and Tweak Guides for Windows.docx` | Windows Troubleshooting and Tweak Guides (`/guides/windows/troubleshooting-and-tweaks/`) | Partial | Two Word figures and two tables (6 and 19 rows) have web counterparts. Word contains 10 hyperlink elements. The combined web article lists three distinct source-authored URLs and the transcript drops inline link structure. |
| `Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Troubleshooting and Tweak Guides for Windows.pdf` | Windows Troubleshooting and Tweak Guides (`/guides/windows/troubleshooting-and-tweaks/`) | Partial | All 16 pages are transcribed alongside the Word edition. The PDF contains 10 URI annotations. The HTML transcript drops the original clickable annotation placement. |
| `Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Ultimate Performance (Customized).pdf` | Windows Performance Suite (`/guides/windows/performance-suite/`) | Partial | All six pages have text. Per-setting layout and title hierarchy are flattened into the suite transcript, which has a single cross-plan comparison table. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Basic Protection Against to Unauthorized Access.bat` | Windows Security-On Bundle (`/guides/windows/security-on/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Compact Windows.bat` | Compact and Uncompact Windows (`/guides/windows/compact-and-uncompact/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Disable Windows Security.reg` | Windows Security-Off Bundle (`/guides/windows/security-off/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Disable Windows Update.reg` | Windows Update Enable and Disable Controls (`/guides/windows/update-controls/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Easy Access.bat` | Windows Security-Off Bundle (`/guides/windows/security-off/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Enable Windows Security.reg` | Windows Security-On Bundle (`/guides/windows/security-on/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Enable Windows Update.reg` | Windows Update Enable and Disable Controls (`/guides/windows/update-controls/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Force HMB to use 64 MB.ps1` | Windows Performance Suite (`/guides/windows/performance-suite/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/HMB Configuration Verification.ps1` | Windows Performance Suite (`/guides/windows/performance-suite/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/HPC.pow` | Windows Performance Suite (`/guides/windows/performance-suite/`) | Partial | Binary power scheme appears in the source ledger through an original-file link. The site has no transcript for the binary. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Highest Performance.pdf` | Windows Performance Suite (`/guides/windows/performance-suite/`) | Partial | All 24 pages have text. The suite shows a single cross-plan comparison table. The original per-plan setting layout is flattened in this transcript and its seven PDF URI annotations are not rendered as source links. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Internet Download Manager Activation.ps1` | Internet Download Manager Activation Source Review (`/guides/windows/idm-activation-source-review/`) | Partial | Blocked by the current publication policy. The review record identifies the file and withholds operational content. |
| `Setups/OS Environment/Windows/Tweaks for Windows/NOTE FOR PERFORMANCE AND SECURITY.txt` | Windows Performance Suite (`/guides/windows/performance-suite/`) | OK | Published text transcript and source ledger entry. |
| `Setups/OS Environment/Windows/Tweaks for Windows/OfflineInsiderEnroll.cmd` | Offline Insider Enroll (`/guides/windows/offline-insider-enroll/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Performance.bat` | Windows Performance Suite (`/guides/windows/performance-suite/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Registry Tweaks to Make Windows Faster.reg` | Windows Performance Suite (`/guides/windows/performance-suite/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Restore Windows Services To Default Settings.bat` | Restore Windows Services to Default Settings (`/guides/windows/restore-services-defaults/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Security Off.bat` | Windows Security-Off Bundle (`/guides/windows/security-off/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Security On.bat` | Windows Security-On Bundle (`/guides/windows/security-on/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/TakeControl (Revert).reg` | Windows Performance Suite (`/guides/windows/performance-suite/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/TakeControl.reg` | Windows Performance Suite (`/guides/windows/performance-suite/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Tools of Tweaks.ps1` | Remote Tweak Bootstrap Review (`/guides/windows/remote-tweak-bootstrap-review/`) | Partial | Review-only by the current publication policy. The review record identifies the file and withholds operational content. |
| `Setups/OS Environment/Windows/Tweaks for Windows/UPC.pow` | Windows Performance Suite (`/guides/windows/performance-suite/`) | Partial | Binary power scheme appears in the source ledger through an original-file link. The site has no transcript for the binary. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Ultra Performance.pdf` | Windows Performance Suite (`/guides/windows/performance-suite/`) | Partial | All 23 pages have text. The suite shows a single cross-plan comparison table. The original per-plan setting layout is flattened in this transcript and its seven PDF URI annotations are not rendered as source links. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Uncompact Windows.bat` | Compact and Uncompact Windows (`/guides/windows/compact-and-uncompact/`) | OK | Published source transcript and ledger entry. Source remains a separate repository asset. |
| `Setups/OS Environment/Windows/Tweaks for Windows/Windows Activation.ps1` | Windows Activation Source Review (`/guides/windows/windows-activation-source-review/`) | Partial | Blocked by the current publication policy. The review record identifies the file and withholds operational content. |
| `Setups/Programming Related/Software Troubleshooting and Configurations.docx` | Software Troubleshooting and Configurations (`/guides/shared/software-troubleshooting-configurations/`) | Partial | Both editions are transcribed, with zero native source tables in the Word file. Five Word paragraphs use native numbering and 14 hyperlink elements appear in the XML. The web transcript does not preserve that numbering or the inline link structure. No separate per-tool code blocks are present. |
| `Setups/Programming Related/Software Troubleshooting and Configurations.pdf` | Software Troubleshooting and Configurations (`/guides/shared/software-troubleshooting-configurations/`) | Partial | All four pages are transcribed. The PDF includes four URI and five internal link annotations. The web transcript is a plain block with page labels, without inline link structure or distinct per-tool sections and code blocks. |
| `Setups/Programming Related/n8n Local Docker Compose Reference Guide.pdf` | n8n + Docker Compose (`/guides/shared/n8n-local-docker-compose/`) | Partial | All ten numbered sections and all six distinct raster images are present. PDF images are repeated as separate placements. Several site captions describe a different screenshot or purpose from the pixels. Two source URLs split across lines had broken rendered destinations and were repaired on the branch. Exact PDF layout still differs. |
| `Setups/Softwares_Apps_Extensions Configurations/Enforce Extension on Google Chrome.txt` | Chrome extension policy how-to | Missing | Stored as a secondary review source. No article route or placement maps to it. |
| `Setups/Softwares_Apps_Extensions Configurations/How to add Brave Search on other Browsers.txt` | Brave Search custom search settings reference | Missing | Stored as a secondary review source. No corresponding site entry. |
| `Setups/Softwares_Apps_Extensions Configurations/Xiaomi AX6000 Router Settings/Xiaomi AX6000.docx` | Xiaomi AX6000 router settings, Word edition | Missing | Publication held by the existing review boundary. The Word file contains 11 drawings and the site has no router article. |
| `Setups/Softwares_Apps_Extensions Configurations/Xiaomi AX6000 Router Settings/Xiaomi AX6000.pdf` | Xiaomi AX6000 router settings, PDF edition | Missing | Same subject and filename stem as the Word edition. Existing audit classifies the router bundle as private configuration. No article route. |
| `Tech Stack Setup Guide.md` | Repository setup, website development, operator walkthrough and failure diagnostics | Missing | No mapped guide. Individual OS guides overlap with some steps. The end-to-end setup and recovery walkthrough is absent. |

The 52 guide and reference source rows contain **8 Missing**, **18 Partial** and **26 OK** entries. Review-only and blocked rows describe current publication boundaries.

### Unmapped supporting files

| Source file | Type | Disposition |
| --- | --- | --- |
| `Setups/Softwares_Apps_Extensions Configurations/Adguard App Settings.adg` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Adguard Extension Settings.json` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Blocked Site.csv` | Configuration list export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Browsers Flags/Browser Flags-1.png` | Browser-flags reference screenshot | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Browsers Flags/Browser Flags-2.png` | Browser-flags reference screenshot | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Custom-Adobe Acrobat_MS Word Settings.joboptions` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Enhancer For Youtube Settings.txt` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Flameshot.conf` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Hardware Specification and Configuration.txt` | Hardware profile and configuration note | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Improve Youtube Settings.json` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Kaspersky Premium.cfg` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Kaspersky Total Security.cfg` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/ProcessLasso Settings.INI` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/ReVancedManager_settings.json` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/RevoUninstallerPSettings.rupset` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/UblockOriginConfig.txt` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/UblockOriginLiteConfig.json` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/UniGetUI Settings.json` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/W10Privacy.ini` | Application profile or settings export | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Xiaomi AX6000 Router Settings/1.png` | Router companion screenshot | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Xiaomi AX6000 Router Settings/10.png` | Router companion screenshot | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Xiaomi AX6000 Router Settings/11.png` | Router companion screenshot | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Xiaomi AX6000 Router Settings/2.png` | Router companion screenshot | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Xiaomi AX6000 Router Settings/3.png` | Router companion screenshot | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Xiaomi AX6000 Router Settings/4.png` | Router companion screenshot | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Xiaomi AX6000 Router Settings/5.png` | Router companion screenshot | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Xiaomi AX6000 Router Settings/6.png` | Router companion screenshot | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Xiaomi AX6000 Router Settings/7.png` | Router companion screenshot | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Xiaomi AX6000 Router Settings/8.png` | Router companion screenshot | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/Xiaomi AX6000 Router Settings/9.png` | Router companion screenshot | Secondary review. Unmapped in the public site. |
| `Setups/Softwares_Apps_Extensions Configurations/wastenotime-settings.json` | Application profile or settings export | Secondary review. Unmapped in the public site. |

## Duplicates, placement and navigation

- **Duplicate editions.** The two pairs named *Troubleshooting and Tweak Guides for Windows* and *Software Troubleshooting and Configurations* each map to a single guide. Their transcripts are presented separately on the same route. The similarly named Xiaomi AX6000 Word and PDF files form a third pair outside the site.
- **Repeated driver figure.** Two differently named web assets, `03-prevent-installation-policy.png` and `05-device-manager-blocked-status.png`, are byte-identical. The source repeats that Group Policy raster on PDF pages 4 and 6. The website gives them different captions. The repeated artwork is source-authored. The caption assignment is the migration gap.
- **Cross-placement.** n8n and Software Troubleshooting are each one canonical route with multiple platform placements. The Windows installation-directory guide is categorized by its subject even though its original file sits under Android.
- **Reachability.** Starting at the homepage reached all 41 sitemap routes through internal links. The 404 page is a fallback template. Android Troubleshooting is an intentional empty collection whose source folder has no mapped troubleshooting article.

## Remaining link and fidelity gaps

- Six live external destinations returned 404 across 108 probed HTTPS URLs. Nine other requests returned 403 and remain inconclusive. Twenty-five URLs were skipped because they used HTTP, reserved example hosts, or local services. The counts describe the crawl of rendered links and do not include every PDF annotation.
- The branch fixes the moved LinuxShout snapd article and restores the complete Windows Update Catalog destination from the Windows troubleshooting originals. Both destinations were verified. [LinuxShout](https://linux.how2shout.com/solve-error-cannot-communicate-with-server-dial-unix-run-snapd-socket/) · [Windows Update Catalog](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5015684)
- The remaining 404s are the LikeGeeks Kivy tutorial and a Microsoft Windows Mobile MCSF customization answer-file page. The reconstructed Microsoft URL also returns 404. No equivalent destination from the same source was confirmed.
- Several driver-blocking and n8n image descriptions require editorial correction. The n8n port-configuration slot, for example, displays PowerShell output instead of the diagram named by its alt text. The driver notification slot contains a publisher logo. Those descriptions remain as written.
- No omitted operational guide, missing list, image, table, or instruction has been added. The source dispositions for intentionally withheld material remain in place.

## Verification

The pre-edit ZIP is `work/docs-site-content-baseline.zip` beside the clone. The local tag `docs-site-ux-audit-baseline` preserves the exact starting Git revision.

The protected-path diff exited **0** with empty output. The working-tree check also returned an empty diff. The website build updates provenance metadata at build time. Its generated changes were discarded from the working tree after verification.

```text
git diff --exit-code docs-site-ux-audit-baseline HEAD -- Setups "README.md" "Tech Stack Setup Guide.md" "AI Documentation Notes.md" CLI knowledge-base/src/content knowledge-base/src/data knowledge-base/public knowledge-base/scripts knowledge-base/tests ":(glob)**/*.mjs"
```

All seven `.reg` files are byte-identical to the baseline in Git. Five have UTF-16 LE BOMs. `Enable Windows Security.reg` and `Disable Windows Security.reg` lack that BOM in the baseline.

| Check | Result |
| --- | --- |
| Type check and static build | Astro check reported 0 errors, warnings and hints. The build produced 42 HTML pages. The artifact verifier found no broken local targets among 162 output files. |
| Content and reference verification | 25 guide records, 79 `Setups` files and 22 supplementary primary references passed site verification. Paired baseline and branch HTML matched for rendered guide headings, paragraphs, lists, tables, code text, citations, image sources and alt text across 42 pages. |
| Live and local crawls | 41 sitemap routes and the 404 template responded. The branch crawl found no broken internal links or anchors, missing image targets or orphan guide routes. |
| Browser and unit checks | 17 unit checks and 51 existing Playwright runs passed on desktop, tablet and mobile Chromium profiles. The focused browser checks covered keyboard skip and search, driver image orientation, lazy loading, print expansion and restoration. |
| Responsive and accessibility review | 135 browser page/viewport checks across 320, 900 and 1,440 CSS px. Axe WCAG-tagged scans covered all 42 pages in dark mode and nine representative pages in light mode with no automated violations in that run. Manual assistive technology conformance and the documented alt-text defects remain outside that automated result. |

### Lighthouse before and after

Lighthouse 13.3.0 and Chrome 159 tested the pinned baseline and branch builds using the same loopback HTTP setup and the standard mobile and desktop presets. Each cell reports one measured run per build and viewport. The HTTP-only preview triggered the HTTPS audit, which left Best Practices at 81.

| Page | Preset | Performance | Accessibility | Best Practices | SEO | Agentic Browsing |
| --- | --- | --- | --- | --- | --- | --- |
| Homepage | mobile | 78 → 80 | 100 → 100 | 81 → 81 | 100 → 100 | 100 → 100 |
| Homepage | desktop | 99 → 100 | 100 → 100 | 81 → 81 | 100 → 100 | 100 → 100 |
| All Guides | mobile | 78 → 82 | 98 → 100 | 81 → 81 | 100 → 100 | 100 → 100 |
| All Guides | desktop | 99 → 99 | 98 → 100 | 81 → 81 | 100 → 100 | 100 → 100 |
| n8n + Docker Compose | mobile | 73 → 79 | 100 → 100 | 81 → 81 | 100 → 100 | 100 → 100 |
| n8n + Docker Compose | desktop | 98 → 99 | 100 → 100 | 81 → 81 | 100 → 100 | 100 → 100 |

### Branch commits

| Commit | Files |
| --- | --- |
| `171a225` Improve guide directory search and filters | `GuideCard.astro`, `GuideDirectory.astro`, `pages/index.astro`, `pages/[os]/index.astro`, `global.css` |
| `7472893` Add site themes and accessible navigation controls | `SiteHeader.astro`, `SiteSidebar.astro`, `BaseLayout.astro`, `pages/[os]/[category].astro`, `global.css` |
| `4a6d445` Improve guide reading and repair references | `GuideFigure.astro`, `pages/guides/[...slug].astro`, `global.css` |
| `5cef138` Document site migration gaps and verification | `docs-audit/MISSING_CONTENT_REPORT.md` |

## Technical Resources refresh resolution (2026-12-25)

Following the initial audit, the refresh phase on `docs-site-ux-audit` implemented the approved redesign, source-backed companion recovery, documentation updates, and hosted-URL cleanup while preserving existing guide transcripts, system scripts, and GitHub Pages deployment settings:

1. **Redesign and visual cleanup:** Replaced emerald-aurora gradients, decorative badges, and promotional slogans with a high-contrast slate-and-cobalt design system (`src/styles/library.css`, loaded after `global.css` in both custom and Starlight routes), search-first homepage, 4-tab mobile navigation, and accessible keyboard-scrollable companion tables.
2. **Recovered missing references (6 standalone `/reference/` pages):**
   - `CLI` → `/reference/terminal-quick-reference/`
   - `How to add Brave Search on other Browsers.txt` → `/reference/add-brave-search/`
   - `Enforce Extension on Google Chrome.txt` → `/reference/chrome-extension-policy/`
   - `README.md` → `/reference/repository-overview/`
   - `Tech Stack Setup Guide.md` → `/reference/knowledge-base-setup/`
   - `AI Documentation Notes.md` (+ `AGENTS.md`, `AIO.md`, `Project-Operating-Directives.md`) → `/reference/agent-documentation-map/`
3. **Recovered partial guide fidelity gaps (7 guide-attached companion sections):**
   - `windows-powershell-cmd`: summarized the Word tables and added shell distinctions and corrected PowerShell quoting.
   - `windows-block-driver-installation`: added pixel-verified screenshot map (flagging duplicate Figure 5 and publisher-logo Figure 6), Windows Home edition caveat, and rollback steps.
   - `windows-troubleshooting-compendium`: summarized the original hyperlink topics and added official recovery references and legacy labels.
   - `software-troubleshooting-configurations`: restored 5 numbered topics, 3 internal Windows cross-references, copyable snippets, modern Java 17/21 and WSLg notes, and flagged the dead LikeGeeks 404 URL.
   - `n8n-local-docker-compose`: added pixel-verified figure map reconciling Figures 2–6 (terminal captures vs. diagram captions) plus version-pinning and backup checks.
   - `windows-performance-suite`: reconciled table conflicts against the updated 24-page `Highest Performance.pdf` and 23-page `Ultra Performance.pdf` (`24a5733`), documented binary `.pow` import/rollback commands, indexed 18 `Ultimate Performance (Customized).pdf` subgroups, and restored all 7 PDF URI links.
   - `windows-power-options`: indexed all 1,195 pages (highlighting `p. 92–98` Power Slider and `p. 1080–1173` Power Settings while labeling `p. 380–1079` legacy Windows 10 Mobile/MCSF) and restored 2 Power Slider screenshots from pages 92 and 97.
4. **Preserved boundaries:** `Xiaomi AX6000.docx`/`.pdf` and its 11 router screenshots remain excluded (private credentials/network config); the 5 review-only/blocked operational guides remain withheld; `.reg`/`.bat`/`.ps1`/`Setups/` remain byte-identical to baseline.
5. **Hosted URL cleanup:** Removed all hosted Pages URL mentions from tracked documentation and rendered HTML bodies while retaining `site` and `base` in `knowledge-base/astro.config.mjs` and `.github/workflows/technical-resources-pages.yml`.

### Refresh verification summary (2026-12-25)

| Check | Result |
| --- | --- |
| Unit tests (`npm run test:unit`) | **17 / 17 passed** (`0` failures) |
| Type & static check (`npm run check`) | **0 errors, 0 warnings, 0 hints** across 37 files |
| Production build & artifact verify (`npm run build`) | **49 HTML pages** built and Pagefind-indexed; **177 files** verified with 0 broken local links, 0 prohibited assets, 0 secret signatures |
| Playwright E2E + Axe matrix (`technical-resources.spec.mjs`) | **54 / 54 passed** across desktop, tablet, and mobile Chromium (including `/reference/`, companion visuals, and 0 serious/critical Axe violations) |
| Baseline guide text parity | **25 / 25 guides** matched baseline rendered text, tables, commands, captions, and alt text verbatim (`0` differences outside added companion sections) |
| Hosted URL scan | **0** mentions in tracked documentation outside `knowledge-base/astro.config.mjs`; **0** mentions in rendered HTML bodies across all 49 pages |
| Protected files & `.reg` check | `Setups/`, `CLI`, `knowledge-base/scripts/`, `knowledge-base/public/assets/guides/`, and `.github/workflows/` verified byte-identical to baseline |

## QA follow-up

The earlier inventory describes the pinned audit baseline. The three Windows companions now distinguish verified guidance from historical references.

| Source file | Guide or section | Status | Notes |
| --- | --- | --- | --- |
| `Stop Windows from installing drivers for specific devices.pdf` | Choose the driver policy and verify what it blocks | Partial | The companion distinguishes device instance IDs from shared hardware IDs and explains the consequences of retroactive blocking. The original screenshots and captions are preserved, with a separate figure map. |
| `Powershell and CMD Commands.docx` | PowerShell and Command Prompt side by side | OK | The companion restores three separate tables of 7, 2, and 2 rows. A dash marks each empty source cell. Examples use documented shell syntax and a placeholder user name. |
| `Troubleshooting and Tweak Guides for Windows.docx` / `.pdf` | Windows servicing, recovery commands, and source references | Partial | The companion accounts for all ten shared hyperlinks by source and PDF page. Two historical articles link to their original destinations. The other entries record the source and point to current guidance where available. The servicing cards distinguish LTSC 2021 from the General Availability Channel. |

The All Guides directory searches attached companion notes with the parent guide. Guide-type filters also include matching references that have no operating-system tag.
