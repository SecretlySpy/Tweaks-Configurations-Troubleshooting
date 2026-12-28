---
title: AI agent instructions and project files
description: Locate the repository’s agent entry points, operating rules, specialist workflows, and project templates.
sources:
  - AI Documentation Notes.md
  - AGENTS.md
  - AIO.md
  - Project-Operating-Directives.md
keywords: [agent framework, Codex, Claude, Gemini, AGENTS, AIO, project templates, skills]
---

<ol class="visual-path">
  <li><strong>Start at repo root</strong><span>Read the root entry file for your agent client before modifying any folder.</span></li>
  <li><strong>Walk down the path</strong><span>Check every parent directory down to the target file for a closer <code>AGENTS.md</code>.</span></li>
  <li><strong>Select the specialist</strong><span>Match the deliverable to the routing table in <code>AIO.md</code> and run its required checks.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> When two instruction files touch the same topic, the file closer to the edited directory specializes the broader repository rule unless a higher-priority safety rule applies.</p>

## Worked nested-folder precedence example

Suppose you are editing a stylesheet at `knowledge-base/src/styles/library.css`. Follow this resolution chain from repository root down to the target directory:

<ol class="trace-chain">
  <li>
    <strong>1. Repository root rules</strong>
    Global verification, safety, and no-fabrication standards apply everywhere.
    <code>AGENTS.md</code>
  </li>
  <li>
    <strong>2. Routing &amp; shared directives</strong>
    Pick the specialist role (coding / web design) and apply privacy and handover boundaries.
    <code>AIO.md</code> · <code>Project-Operating-Directives.md</code>
  </li>
  <li>
    <strong>3. Directory-scoped override</strong>
    Check <code>knowledge-base/</code> and <code>knowledge-base/src/</code> for closer <code>AGENTS.md</code> files; if none exists, root rules stay active while package scripts (<code>npm run check</code>, <code>npm run build</code>) govern verification.
    <code>knowledge-base/src/styles/library.css</code>
  </li>
</ol>

## Repository entry points and roles

| File or directory | Role |
| --- | --- |
| [AGENTS.md](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/blob/main/AGENTS.md) | Repository engineering protocol and verification rules |
| [AIO.md](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/blob/main/AIO.md) | Task routing and specialist selection |
| [Project Operating Directives](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/blob/main/Project-Operating-Directives.md) | Shared environment, privacy, and handover rules |
| [Specialist workflows](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/blob/main/AI%20Configs/AI%20Skills/_INDEX.md) | 16 specialist skills and three durable skills in unified Markdown and package formats |
| [Project templates](https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/tree/main/AI%20Configs/Project%20Guidelines) | Reusable project documentation |

For Codex, inspect the repository root `AGENTS.md` and any closer directory’s `AGENTS.md` governing the files you touch. The repository also ships Claude and Gemini entry files; available tools and skills depend on the client runtime and local configuration.

## Official reference

- [Custom instructions with AGENTS.md (OpenAI Codex Docs)](https://developers.openai.com/codex/guides/agents-md)
