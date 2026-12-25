---
title: Verified figure map and operational notes
description: Maps each extracted n8n PDF screenshot to its actual terminal or diagram contents and summarizes version-pinning and backup checks.
guide: n8n-local-docker-compose
sources:
  - Setups/Programming Related/n8n Local Docker Compose Reference Guide.pdf
keywords: [n8n, Docker Compose, WSL 2, PostgreSQL, SearXNG, healthz, backup, captions, verification]
platforms: [windows, linux]
category: application-setup
---

<ol class="visual-path"><li>Check WSL</li><li>Inspect containers</li><li>Test health</li></ol>


## Verified figure-to-screenshot map

The six image captions in the restored visuals section above remain preserved verbatim from the earlier extraction. Direct visual review of the extracted PNGs shows that Figures 2–6 are terminal verification captures rather than separate architecture diagrams:

| Extracted figure | What the image actually shows | Matching verification step |
| --- | --- | --- |
| `01-n8n-stack-overview.png` | **Local n8n Architecture** diagram (`localhost:5678` → `n8n 2.48.5` → PostgreSQL 18, Ubuntu WSL 2 `~/n8n`, SearXNG, Sandbox API, privileged DinD Sandbox runner, external task runner). | Matches its caption. |
| `02-architecture-and-checks.png` | Windows PowerShell output of `wsl --list --verbose` showing `docker-desktop` and `Ubuntu` both `Running` on WSL version `2`. | Host prerequisite check. |
| `03-sandbox-runner-security.png` | Ubuntu WSL terminal running `docker compose config --quiet` and `docker compose config --services` (`searxng`, `postgres`, `sandbox-certs`, `sandbox-api`, `n8n`, `runners`, `sandbox-runner-1`). | Compose manifest validation, not a security-boundary diagram. |
| `04-container-topology.png` | Ubuntu WSL terminal running `docker compose ps` with running container states and `127.0.0.1:5678->5678/tcp` binding. | Live container status check, not a network diagram. |
| `05-runner-architecture.png` | Ubuntu WSL terminal showing an HTTP `200 OK` JSON response (`{"status":"ok"}`) from the n8n `/healthz` check. | Service health verification, not a runner flowchart. |
| `06-port-configuration.png` | Ubuntu WSL terminal showing PostgreSQL entity row counts (`credentials_entity: 0`, `execution_entity: 0`). | Database initialization check, not a port-conflict diagram. |

## Operational notes and version boundaries

- **Pinned snapshot vs. current docs:** The source PDF documents a local stack pinned to **`n8n@2.48.5`** with PostgreSQL 18 on Ubuntu WSL 2 (recorded November 19, 2026). Check n8n’s current Compose instructions before upgrading major versions or changing environment variables.
- **Privileged DinD runner boundary:** Keep every published port bound strictly to loopback (`127.0.0.1`) so neither n8n nor the privileged Docker-in-Docker sandbox runner is reachable from the LAN or internet.
- **Backups before updates.** Back up the persistent `.n8n` directory, the encryption key, and any external file storage. Use PostgreSQL backup tools for a consistent database snapshot. Store workflow and credential exports outside the container and test recovery in isolation. [n8n backup and restore guide](https://docs.n8n.io/deploy/host-n8n/keep-n8n-running/backup-and-restore)

## Official references

- [Install n8n with Docker Compose (n8n Docs)](https://docs.n8n.io/hosting/installation/server-setups/docker-compose/)
- [Back up and restore n8n (n8n Docs)](https://docs.n8n.io/deploy/host-n8n/keep-n8n-running/backup-and-restore/)
- [n8n CLI commands (n8n Docs)](https://docs.n8n.io/hosting/cli-commands/)
- [Docker Desktop WSL 2 backend (Docker Docs)](https://docs.docker.com/desktop/features/wsl/)
- [Basic commands for WSL (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/wsl/basic-commands)
