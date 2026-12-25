---
title: Run the knowledge base locally
description: Install the website dependencies, preview the production build, and distinguish website checks from system-tweak procedures.
sources:
  - Tech Stack Setup Guide.md
keywords: [setup, Astro, GitHub Pages, local preview, Node, npm, build, Playwright]
category: application-setup
---

<ol class="visual-path"><li>Install</li><li>Build</li><li>Preview</li></ol>


## Website workflow

Use a local clone with Node.js that satisfies the `engines` field in `knowledge-base/package.json`. The Pages workflow uses Node 24.

1. Open a terminal in `knowledge-base/` and run `npm ci` to install the lockfile's dependencies.
2. Run `npm run build` to extract the reviewed sources and produce the static website in `dist/`.
3. Run `npm run preview` and open the URL Astro prints. Keep the repository subpath when opening a guide from the preview.
4. For the full test suite, use the [repository's browser setup and test instructions](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/tree/main/knowledge-base). The website build reads source files without running their operating-system commands.

If you are changing styles or articles interactively, run `npm run dev` instead. If links work at the homepage but fail on a deeper page, check that you opened the base path printed by Astro. If the build fails on dependencies, verify the Node version before reinstalling the lockfile.

[Astro CLI reference (dev, build, and preview)](https://docs.astro.build/en/reference/cli-reference/)

## Check the local preview

<figure>
  <img src="/Tweaks-Configurations-Troubleshooting/assets/companions/directory-preview.png" width="1120" height="740" loading="lazy" alt="All Guides showing Add Brave Search to Chrome with the Application setup filter selected" />
  <figcaption>Open All Guides, search for Brave Search, and choose Application setup. Keep All operating systems selected. The Chrome shortcut guide should appear.</figcaption>
</figure>

## Find the matching operating-system walkthrough

- **Windows:** use the operator guide's Windows prerequisites and workflow for the exact tweak or recovery operation. Confirm where administrator rights and a rollback are required before proceeding.
- **Linux:** check the distribution and version against the Debian-based instructions. Review the affected service or setting before making changes.
- **Android:** use the ADB or Termux section that matches the operation. Confirm the device and connection before using ADB.

The root setup guide separates installation prerequisites, operating-system procedures, profile imports, and failure diagnostics. Open the original below for the operating-system steps that apply to your environment.
