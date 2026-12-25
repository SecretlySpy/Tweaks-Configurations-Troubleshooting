---
title: Verified figure map and operational notes
description: Pairs each extracted n8n PDF screenshot directly with its command and corrected caption, and summarizes version-pinning and backup checks.
guide: n8n-local-docker-compose
sources:
  - Setups/Programming Related/n8n Local Docker Compose Reference Guide.pdf
keywords: [n8n, Docker Compose, WSL 2, PostgreSQL, SearXNG, healthz, backup, captions, verification]
platforms: [windows, linux]
category: application-setup
---

<ol class="visual-path">
  <li><strong>Check WSL 2 host</strong><span>Confirm both <code>docker-desktop</code> and your Ubuntu distro run on WSL version <code>2</code>.</span></li>
  <li><strong>Validate &amp; inspect stack</strong><span>Check the Compose manifest, verify all expected services are running, and confirm loopback port binding.</span></li>
  <li><strong>Verify health &amp; database</strong><span>Test <code>/healthz</code>, confirm PostgreSQL initialized cleanly, and verify a saved workflow survives restart.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> If any service is missing or restarting, inspect its logs (<code>docker compose logs &lt;service&gt;</code>) before restarting the entire stack. Always redact secrets and credentials before sharing logs.</p>

<div class="video-callout">
  <div>
    <strong>Concept walkthrough · What is Docker Compose? (Docker Official)</strong>
    <p>Short official overview explaining how Compose service definitions map to running local containers, networks, and persistent volumes.</p>
  </div>
  <a href="https://www.youtube.com/watch?v=f3xb7kt_dH4" rel="noreferrer">Watch on YouTube ↗</a>
</div>

## Figures 2–6 paired with exact commands and corrected captions

Direct review of the extracted PDF images shows that **Figures 2–6 are terminal verification captures**, not separate architecture diagrams. The preserved source captions remain untouched in *Restored document visuals and tables* below; use these side-by-side pairs to match each screenshot to the exact command and expected output:

<div class="figure-gallery">
  <div class="figure-card">
    <span class="figure-card-label">Figure 2 · Host WSL 2 check (Windows PowerShell)</span>
    <pre>wsl --list --verbose</pre>
    <figure>
      <img src="/Tweaks-Configurations-Troubleshooting/assets/guides/n8n-local-docker-compose/02-architecture-and-checks.png" alt="PowerShell output of wsl --list --verbose showing docker-desktop and Ubuntu running on WSL version 2" width="679" height="143" loading="lazy" decoding="async" />
      <figcaption><strong>Corrected caption:</strong> Windows PowerShell confirming both <code>docker-desktop</code> and <code>Ubuntu</code> are <code>Running</code> on WSL version <code>2</code>.</figcaption>
    </figure>
  </div>

  <div class="figure-card">
    <span class="figure-card-label">Figure 3 · Compose manifest validation (Ubuntu WSL)</span>
    <pre>docker compose config --quiet &amp;&amp; docker compose config --services</pre>
    <figure>
      <img src="/Tweaks-Configurations-Troubleshooting/assets/guides/n8n-local-docker-compose/03-sandbox-runner-security.png" alt="Ubuntu WSL terminal running docker compose config --quiet and --services listing seven stack services" width="748" height="137" loading="lazy" decoding="async" />
      <figcaption><strong>Corrected caption:</strong> Validates <code>compose.yml</code> syntax and lists the 7 services (<code>searxng</code>, <code>postgres</code>, <code>sandbox-certs</code>, <code>sandbox-api</code>, <code>n8n</code>, <code>runners</code>, <code>sandbox-runner-1</code>)—not a security diagram.</figcaption>
    </figure>
  </div>

  <div class="figure-card">
    <span class="figure-card-label">Figure 4 · Live container status &amp; loopback port (Ubuntu WSL)</span>
    <pre>docker compose ps</pre>
    <figure>
      <img src="/Tweaks-Configurations-Troubleshooting/assets/guides/n8n-local-docker-compose/04-container-topology.png" alt="Ubuntu WSL terminal running docker compose ps showing running containers and 127.0.0.1:5678 loopback port binding" width="1534" height="247" loading="lazy" decoding="async" />
      <figcaption><strong>Corrected caption:</strong> Confirms healthy/running containers and verifies n8n is bound strictly to loopback (<code>127.0.0.1:5678-&gt;5678/tcp</code>)—not a network diagram.</figcaption>
    </figure>
  </div>

  <div class="figure-card">
    <span class="figure-card-label">Figure 5 · n8n health endpoint check (Ubuntu WSL)</span>
    <pre>curl -i http://127.0.0.1:5678/healthz</pre>
    <figure>
      <img src="/Tweaks-Configurations-Troubleshooting/assets/guides/n8n-local-docker-compose/05-runner-architecture.png" alt="Ubuntu WSL terminal showing HTTP 200 OK JSON status ok from the local n8n /healthz endpoint" width="1400" height="151" loading="lazy" decoding="async" />
      <figcaption><strong>Corrected caption:</strong> Expect HTTP <code>200 OK</code> with <code>{"status":"ok"}</code> before opening the browser editor—not a runner flowchart.</figcaption>
    </figure>
  </div>

  <div class="figure-card">
    <span class="figure-card-label">Figure 6 · PostgreSQL initialization check (Ubuntu WSL)</span>
    <pre>docker compose exec postgres psql -U n8n -d n8n -c "SELECT count(*) FROM credentials_entity;"</pre>
    <figure>
      <img src="/Tweaks-Configurations-Troubleshooting/assets/guides/n8n-local-docker-compose/06-port-configuration.png" alt="Ubuntu WSL terminal showing PostgreSQL entity row counts confirming a freshly initialized n8n schema" width="716" height="107" loading="lazy" decoding="async" />
      <figcaption><strong>Corrected caption:</strong> Confirms PostgreSQL initialized n8n tables cleanly (<code>credentials_entity: 0</code>, <code>execution_entity: 0</code>)—not a port-conflict diagram.</figcaption>
    </figure>
  </div>
</div>

## Complete figure-to-screenshot reference table

| Extracted figure | What the image actually shows | Matching verification step |
| --- | --- | --- |
| `01-n8n-stack-overview.png` | **Local n8n Architecture** diagram (`localhost:5678` → `n8n 2.48.5` → PostgreSQL 18, Ubuntu WSL 2 `~/n8n`, SearXNG, Sandbox API, privileged DinD Sandbox runner, external task runner). | Matches its caption. |
| `02-architecture-and-checks.png` | Windows PowerShell output of `wsl --list --verbose` showing `docker-desktop` and `Ubuntu` both `Running` on WSL version `2`. | Host prerequisite check. |
| `03-sandbox-runner-security.png` | Ubuntu WSL terminal running `docker compose config --quiet` and `docker compose config --services`. | Compose manifest validation. |
| `04-container-topology.png` | Ubuntu WSL terminal running `docker compose ps` with running container states and `127.0.0.1:5678->5678/tcp` binding. | Live container status check. |
| `05-runner-architecture.png` | Ubuntu WSL terminal showing HTTP `200 OK` JSON response (`{"status":"ok"}`) from `/healthz`. | Service health verification. |
| `06-port-configuration.png` | Ubuntu WSL terminal showing PostgreSQL entity row counts (`credentials_entity: 0`, `execution_entity: 0`). | Database initialization check. |

## Operational notes and version boundaries

- **Pinned snapshot vs. current docs:** The source PDF documents a local stack pinned to **`n8n@2.48.5`** with PostgreSQL 18 on Ubuntu WSL 2 (recorded November 19, 2026). Check n8n’s current Compose instructions before upgrading major versions or changing environment variables.
- **Privileged DinD runner boundary:** Keep every published port bound strictly to loopback (`127.0.0.1`) so neither n8n nor the privileged Docker-in-Docker sandbox runner is reachable from the LAN or internet.
- **Backups before updates:** Back up the persistent `.n8n` directory, your encryption key, and any external file storage, and take a consistent PostgreSQL dump (`pg_dump`). Store workflow and credential exports outside the container and test recovery in isolation before upgrading.

## Official references

- [Install n8n with Docker Compose (n8n Docs)](https://docs.n8n.io/hosting/installation/server-setups/docker-compose/)
- [Back up and restore n8n (n8n Docs)](https://docs.n8n.io/deploy/host-n8n/keep-n8n-running/backup-and-restore/)
- [n8n CLI commands (n8n Docs)](https://docs.n8n.io/hosting/cli-commands/)
- [Docker Desktop WSL 2 backend (Docker Docs)](https://docs.docker.com/desktop/features/wsl/)
- [Basic commands for WSL (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/wsl/basic-commands)
