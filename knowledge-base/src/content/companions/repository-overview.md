---
title: Repository map
description: Find the original operating-system guides, app configuration files, agent documentation, and website build notes.
sources:
  - README.md
keywords: [repository, directory, original sources, knowledge base, evidence]
---

<ol class="visual-path">
  <li><strong>Pick platform</strong><span>Start in the directory matching your operating system or developer stack.</span></li>
  <li><strong>Check the ledger</strong><span>On any guide page, scroll to <em>Sources and traceability</em> for the exact path, SHA-256 hash, and Git revision.</span></li>
  <li><strong>Verify the original</strong><span>Open the linked file under <code>Setups/</code> to confirm figures, formatting, or raw script contents before use.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> When two exports share similar names (such as power plans or Word/PDF pairs), match both the filename and SHA-256 digest in the guide’s traceability ledger.</p>

## Worked trace: guide page to original source file

Every published article links back to its unmodified repository file in three hops:

<ol class="trace-chain">
  <li>
    <strong>1. Published guide page</strong>
    Open <a href="/Tweaks-Configurations-Troubleshooting/guides/windows/power-option-guides/">Windows Power Option Guides</a> and review the updated companion notes and chapter map.
    <code>/guides/windows/power-option-guides/</code>
  </li>
  <li>
    <strong>2. Sources and traceability ledger</strong>
    Check the bottom ledger table for the extraction status, pinned Git commit revision, and file SHA-256 digest.
    <code>#sources → Source document ledger</code>
  </li>
  <li>
    <strong>3. Original file in repository</strong>
    Follow the ledger link directly to the unmodified PDF in GitHub to verify original tables, bookmarks, or figures.
    <code>Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Power Option Guides.pdf</code>
  </li>
</ol>

## Directory map

| What you need | Where it lives |
| --- | --- |
| Windows tweaks, registry files, power schemes, and troubleshooting originals | [Windows sources](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/tree/main/Setups/OS%20Environment/Windows) |
| Debian-based Linux configuration and troubleshooting notes | [Linux sources](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/tree/main/Setups/OS%20Environment/Linux) |
| Xiaomi and Termux notes | [Android sources](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/tree/main/Setups/OS%20Environment/Android) |
| Developer and application troubleshooting | [Programming sources](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/tree/main/Setups/Programming%20Related) |
| Software profiles and browser configuration files | [App configuration sources](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/tree/main/Setups/Softwares_Apps_Extensions%20Configurations) |
| Agent instructions and project templates | [AI Configs](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/blob/main/AI%20Configs/_INDEX.md) |
| Website build, migration tooling, and tests | [Knowledge base source](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/tree/main/knowledge-base) |

Read each guide’s compatibility, warnings, and companion notes before applying settings. Treat device-specific router exports and raw app configuration files as separate material requiring manual review before reuse.

## Official reference

- [Cloning a repository (GitHub Docs)](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)
