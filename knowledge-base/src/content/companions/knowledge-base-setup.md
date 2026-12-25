---
title: Run the knowledge base locally
description: Install the website dependencies, preview the production build, and distinguish website checks from system-tweak procedures.
sources:
  - Tech Stack Setup Guide.md
keywords: [setup, Astro, GitHub Pages, local preview, Node, npm, build, Playwright]
category: application-setup
---

<ol class="visual-path">
  <li><strong>Install locked packages</strong><span>From <code>knowledge-base/</code>, check <code>node --version</code> against <code>package.json</code> and run <code>npm ci</code>.</span></li>
  <li><strong>Build and verify</strong><span>Run <code>npm run build</code> and confirm the artifact verification check passes with zero broken targets.</span></li>
  <li><strong>Preview with subpath</strong><span>Open the full URL Astro prints—including the repository subpath—and refresh a deeper guide route.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> If the homepage opens but deeper links return 404, verify that the address bar includes the required repository base subpath highlighted below.</p>

## Required local preview URL anatomy

Because the static site is configured for GitHub Pages project hosting, every local preview route must keep the `/Tweaks-Configurations-Troubleshooting/` base segment:

<div class="ui-frame">
  <div class="ui-frame-bar">
    <span>Local preview address bar</span>
    <span class="ui-frame-badge">Subpath required</span>
  </div>
  <div class="url-bar" aria-label="Local preview URL structure showing required repository base path">
    <span class="url-part">http://localhost:4321</span>
    <span class="url-part url-part--base">/Tweaks-Configurations-Troubleshooting/</span>
    <span class="url-part url-part--route">all-guides/</span>
  </div>
  <p class="terminal-sample-note"><strong>Keep the highlighted base segment</strong> when navigating or refreshing locally. Visiting <code>http://localhost:4321/all-guides/</code> without the base subpath will return 404.</p>
</div>

## Website workflow

Use a local clone with a Node.js version that satisfies the `engines` field in `knowledge-base/package.json` (the Pages workflow runs Node 24).

```bash
cd knowledge-base
npm ci
npm run build
npm run preview
```

1. `npm ci` installs the exact lockfile dependencies without modifying `package-lock.json`.
2. `npm run build` extracts the reviewed source files, compiles the static site into `dist/`, and runs content, reference-audit, and built-artifact checks without executing any operating-system scripts.
3. `npm run preview` serves `dist/` locally and prints the full preview URL containing `/Tweaks-Configurations-Troubleshooting/`.
4. Use `npm run dev` for live CSS or content editing, and see the [repository’s browser setup and test instructions](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/tree/main/knowledge-base) for unit and Playwright E2E runs.

## Check the local preview

<figure>
  <img src="/Tweaks-Configurations-Troubleshooting/assets/companions/directory-preview.png" width="1120" height="740" loading="lazy" alt="All Guides showing one Chrome shortcut guide with the Application setup filter selected" />
  <figcaption>Open <strong>All Guides</strong> under the repository subpath, enter a guide title, choose its category, and keep <strong>All operating systems</strong> selected to confirm search and filtering work locally.</figcaption>
</figure>

## Find the matching operating-system walkthrough

- **Windows:** Open the specific Windows guide for prerequisites, compatibility scope, administrator requirements, and recovery steps before running any command.
- **Linux:** Verify your Debian-based release and version before applying package, autostart, or kernel settings.
- **Android:** Confirm device identity via ADB or verify your Termux build before touching packages.

The root `Tech Stack Setup Guide.md` separates website prerequisites, operating-system procedures, profile imports, and diagnostics. Open it from Repository sources below for the complete environment notes.

## Official reference

- [Astro CLI reference (`dev`, `build`, and `preview`)](https://docs.astro.build/en/reference/cli-reference/)
