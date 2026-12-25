# Technical Resources knowledge base

Technical Resources is the static, searchable web edition of this repository's operating-system setup, tuning, and troubleshooting material. It preserves source provenance while keeping unsafe or unresolved operational content behind explicit review boundaries.

## Current baseline

- Astro 7 and Starlight generate a static site under the GitHub Pages base path `/Tweaks-Configurations-Troubleshooting/`. Repository documentation intentionally omits the hosted URL while keeping deployment configuration in `astro.config.mjs`.
- The migration inventory covers 79 discovered files: 44 primary sources are mapped to 25 canonical guides, and 35 secondary configuration sources remain in review.
- Thirteen verified companion entries (`src/content/companions/`) add six standalone `/reference/` pages and seven guide-attached companion sections restoring missing tables, numbered steps, figures, links, and conflict notes without modifying existing guide transcripts.
- Public output contains extracted text, verified companion visuals, and traceability metadata—not raw `.bat`, `.cmd`, `.ps1`, `.reg`, or `.pow` files.
- Bookmarks, theme preference (System/Light/Dark), and guided-reading progress stay in browser-local storage; there is no account, database, analytics service, or server API.
- The single Pages workflow runs `npm test`, requires `.nojekyll`, and uploads only `dist`; pushing/deploying to `main` and legacy-file relocation remain separately gated.

## Technical Resources reading experience

- The site name, page title, metadata, and interface references are **Technical Resources**.
- Every published source transcript links to its original file. Extracted PDF text retains reconstructed visual line boundaries and source-page labels, while DOCX/PDF diagrams, screenshots, and tables still require comparison with originals.
- Reading sections follow source pages or paragraph boundaries, not invented instructions. No published document is silently shortened to 24 sections.
- Source command copying excludes decorative captions; an on-page Continue link reveals its hidden target before navigating.
- Previously saved bookmarks and progress migrate from the old browser storage key. When storage is blocked, controls remain usable during the current page view.
- Secondary configuration exports (including possible secrets and personal settings) remain in review until publication-safe filtering is approved.

## Local commands

Run these commands from this directory with Node.js 22.23.4 or newer. Node.js 24 is the prepared CI version.

```powershell
npm ci
npm run dev
npm run check
npm run test:unit
npm run build
npm run references:check-live
npm run test:e2e
```

The Playwright browser is project-local and ignored by Git. Install it when a clean checkout does not already have it:

```powershell
$env:PLAYWRIGHT_BROWSERS_PATH = '.playwright-browsers'
npx playwright install chromium
```

Do not execute migrated operating-system commands as part of website QA.

## Project map

| Path | Purpose |
| --- | --- |
| `content-map.json` | Canonical guide definitions and source-to-route mapping |
| `reference-audit.json` | Per-guide supplementary-reference status, scope, authority, and relationship |
| `scripts/generate-content.mjs` | TXT/script/registry/DOCX/PDF extraction and generated search data |
| `scripts/verify-*.mjs` | Coverage, references, source hashes, publication boundaries, local links/assets, and artifact-sensitive-data checks |
| `src/content/companions/` | Source-backed standalone Reference guides and guide-attached companion sections |
| `src/data/` | Generated guide, source-inventory, and coverage records |
| `src/pages/` | Static routes for overview, collections, categories, guides, reference, saved items, and 404 |
| `src/styles/` | Base layout styles (`global.css`) and refreshed cobalt-slate theme overrides (`library.css`) |
| `tests/` | Unit, security-boundary, local-state, accessibility, and browser-flow checks |
| `Project Guidelines/` | Scope, architecture, verification, decisions, setup, and handover records |

Start with [AI Documentation Notes](Project%20Guidelines/AI%20Documentation%20Notes.md) for the authoritative record map.
