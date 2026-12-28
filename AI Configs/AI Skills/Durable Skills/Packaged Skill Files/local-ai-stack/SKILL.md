---
name: local-ai-stack
description: >-
  Portable, cross-platform local AI performance engineering, hardware auditing,
  automated configuration optimization, and dynamic VRAM reclamation skill for
  Windows, macOS, Linux, and ChromeOS across any AI agent platform (Antigravity,
  OpenAI Codex, Grok Build, Claude Code, Cursor, Gemini CLI, and cloud agents).
  Audits CPU/GPU/VRAM/UMA/RAM/storage and live AI configs, applies Roofline,
  USE, RED, Amdahl, USL, Little's Law, KV-cache, quantization, and sampling
  theory to tune Ollama, LM Studio, Bionic, Hermes, Perplexity, n8n, llama.cpp,
  MLX, vLLM, SGLang, ExLlamaV3, Jan, Open WebUI, and AnythingLLM across major
  model families (Qwen, Gemma, Llama, DeepSeek, Mistral, Phi), and dynamically
  redirects GPU apps to an active iGPU or falls back to tiered hw-accel disable
  (auto-disabling background apps; asking before main browsers). Also audits
  models to auto-pull same-tag upstream updates, flag newer major releases, and
  self-heal locally removed models by redirecting referencing tools.
compatibility: >-
  Agent Skills open spec (agentskills.io). Works across Antigravity, OpenAI
  Codex, Grok Build, Claude Code, Cursor, Gemini CLI, and sandboxed cloud
  agents on Windows, macOS, Linux, and ChromeOS.
metadata:
  version: "4.2.0"
  portable: "true"
  platforms: "windows,macos,linux,chromeos"
---

> Framework integration · Use `local-ai-stack` (Local AI Stack 4.2.0) as a supporting Durable Skill for local inference, model lifecycle, hardware fit, VRAM and runtime tuning. AI Engineering & Prompt Specialist owns AI decisions. Tech Companion owns OS and driver changes. Coding Companion owns implementation. Keep prompt-only edits text-only. Persistent Memory retains recall ownership. Inspect the actual target first. Without access, report unknowns and provide checks. Automatic actions require existing authorization covering each change. Use App Cloner for authorized app-instance isolation. Apply Permission Asker before complex or consequential work; after approval use available planning and learning features within the approved scope. Obtain separate approval for unapproved downloads, removals, application changes and recurring jobs. Preserve prior settings, verify results and provide rollback.

# Local AI Stack — Portable Hardware Audit, Auto-Optimization & Dynamic VRAM Reclamation

Device-agnostic, multi-agent runbook for auditing any machine's hardware and live configurations, dynamically reclaiming discrete-GPU VRAM (via active iGPU redirection or tiered hardware-acceleration disabling), and tuning local AI engines, model families, and workflow orchestrators (**n8n**) across **Windows, macOS, Linux, and ChromeOS**.

> **Modular Progressive-Disclosure References** — Load only the module(s) needed for the active task:
> - **Systems Frameworks, Algorithms & Benchmarking:** [inference-methodology.md](./references/inference-methodology.md)
> - **Model-Family Architectures, Sampling, MoE & Lifecycle Supersession:** [model-families-and-tuning.md](./references/model-families-and-tuning.md)
> - **OS Hardware Audits, Observability & Kernel/Docker GPU Tuning:** [platform-tuning.md](./references/platform-tuning.md)
> - **AI Engine/Client Playbooks & Dynamic GPU Reclamation Catalog:** [ai-tools-and-gpu-reclaim.md](./references/ai-tools-and-gpu-reclaim.md)
> - **n8n Self-Hosted Local AI Setup & Optimization:** [n8n-local-ai.md](./references/n8n-local-ai.md)
> - **Multi-Agent Installation & Cloud-Sandbox Guide:** [agent-platforms.md](./references/agent-platforms.md)
> - *(Optional local-host overlay: if `references/local-host-profile.md` exists on disk alongside this skill and matches the current hostname/hardware, read it for machine-specific baselines; ignore it on all other devices.)*

---

## Multi-Agent & Cross-Device Portability Rules

This skill follows the open **Agent Skills (`agentskills.io`)** specification and runs identically across **Antigravity, OpenAI Codex, Grok Build, Claude Code, Cursor, Gemini CLI, GitHub Copilot**, and cloud/sandboxed agents:

1. **Zero Hardcoded Host Assumptions:** Never assume a GPU, CPU, drive letter, username, or OS from another machine. Always run **Phase 1** dynamically on the current device.
2. **Optional Host Overlay Gate:** Never hard-link a machine-specific host file. Read `references/local-host-profile.md` only when present on disk and matching the live machine.
3. **Cloud / Sandboxed Agent Fallback:** Without local shell access, use the OS audit snippets in [agent-platforms.md](./references/agent-platforms.md) to collect telemetry, then compute exact budgets, configs, and verification steps.
4. **Elevation & Antivirus Hygiene:** Check admin/`sudo` privileges cleanly before hardware/Device Manager/kernel edits; never bypass UAC or OS permissions. On Windows, avoid `Add-Type` C# P/Invoke in PowerShell scripts when `.NET` handles it natively, and use Python/Node for case-sensitive Chromium `Local State` JSON edits.

---

## Autonomous Optimization Workflow (Audit → Analyze → Reclaim → Optimize → Verify)

Whenever asked to audit, optimize, or troubleshoot local AI performance on any device, execute these five phases in order:

### Phase 1 — Hardware & Live Stack Audit
1. **Detect OS & Platform:** Identify Windows, macOS (Apple Silicon vs. Intel), Linux (distro + GPU driver stack), or ChromeOS (Crostini). Load [platform-tuning.md](./references/platform-tuning.md) for OS commands and observability tools (`macmon`, `nvtop`, `amdgpu_top`, `intel_gpu_top`).
2. **Collect Hardware Inventory:** CPU (physical vs. logical cores, P/E-core split, `AVX2`/`AVX-512`/`AMX`/`NEON`, NUMA), RAM (total, uncompressed free, swap/`zram`, UMA vs. discrete VRAM), GPU(s) (**active status** `ConfigManagerErrorCode = 0` / `Status = OK` on Windows or active `/dev/dri/renderD*` nodes on Linux, physically free VRAM / wired limit, backend, ReBAR, PCIe link), and storage (NVMe/SSD, filesystem).
3. **Audit Live Processes & Installed AI Stack:** Capture per-process VRAM usage and discover installed runtimes, clients, and orchestrators (`Ollama`, `LM Studio`, `Bionic`, `Hermes`, `Perplexity Local Inference`, `n8n`, `llama.cpp`, `ik_llama.cpp`, `mlx-lm`, `vLLM`, `SGLang`, `ExLlamaV2/V3`, `llama-swap`, `Jan`, `Open WebUI`, `AnythingLLM`), plus models via manifests/APIs (never stream-read multi-GB blobs on AV-monitored drives).
4. **Always-On Model Lifecycle & Supersession Audit:** Group all downloaded models across every local store by family lineage, parameter/VRAM tier, role/capability, and quantization using [model-families-and-tuning.md](./references/model-families-and-tuning.md). Flag any older model superseded by a newer downloaded release (without falsely flagging distinct VRAM tiers or specialized roles), list active tools referencing it, and ask the user whether to remove the older version and keep only the latest. Never auto-delete models without explicit user confirmation.

### Phase 2 — Theory-Driven Bottleneck & Capacity Analysis
Load [inference-methodology.md](./references/inference-methodology.md) (and [model-families-and-tuning.md](./references/model-families-and-tuning.md) when tuning specific models):
1. **USE & RED Scans:** Audit hardware **Utilization, Saturation, Errors** (USE) and API/workflow **Rate, Errors, Duration** (RED).
2. **Roofline, Amdahl, Gustafson & USL:** Separate compute-bound **Prefill (PP)** from memory-bandwidth-bound **Decode (TG)**, estimate $\text{tok/s}_{\max} \approx \text{BW}_{\text{mem}} / \text{Bytes}_{\text{active}}$, and avoid Universal Scalability Law retrograde contention (over-threading or excess multi-GPU/slot splitting).
3. **Exact Memory Budgeting:** Calculate `Weights + KV Cache + Compute Buffers` across MHA/GQA/MLA/Hybrid-SSM/Sliding-Window/MoE architectures and quant ladders (`Q8_0`, `Q5_K_M`, `Q4_K_M`, `IQ4_XS`, EXL3/QTIP, Unsloth Dynamic, MLX 4-bit), staying strictly below physically free VRAM / safe wired UMA so WDDM/swap/`zram` eviction never triggers.
4. **Concurrency & Thread Sizing:** Apply Little's Law ($L = \lambda W$) → `num_parallel=1`, `max_loaded_models=1` on consumer desktop GPUs (and match `n8n` `N8N_CONCURRENCY_PRODUCTION_LIMIT` strictly to available LLM VRAM slots); size CPU threads to physical P-cores minus 1–2 cores.

### Phase 3 — Dynamic VRAM Reclamation (iGPU Redirect First → Disable Fallback)
Load [ai-tools-and-gpu-reclaim.md](./references/ai-tools-and-gpu-reclaim.md) and execute the two-branch policy:
- **Branch A — Active iGPU Available** *(verified `ConfigManagerErrorCode = 0` / `Status = OK` on Windows or dual `/dev/dri/renderD*` on Linux; skip on Apple Silicon UMA)*: Redirect desktop, browser, and Electron apps to the **iGPU** (`GpuPreference=1;` or `SpecificAdapter=...;GpuPreference=1073741824;` on Windows; `DRI_PRIME=0` / `MESA_VK_DEVICE_SELECT` on Linux), re-enable hardware acceleration on routed apps if disabled, and pin AI engines + `llama-server` binaries to the discrete GPU (`GpuPreference=2;`). **Verify live GPU LUID / DRM routing**; fall back to Branch B for any app ignoring iGPU routing.
- **Branch B — No Active iGPU Available** *(single dGPU or disabled iGPU such as Windows `Code 22: CM_PROB_DISABLED`)*: Fall back to 3-tier hardware-acceleration disabling (and report any disabled physical iGPU):
  - **Tier 1 (Auto-Disable):** Background chat, Electron & utility apps (Discord, Slack, Teams, Spotify, Bitwarden, WebCatalog/Photon, Zoho Mail, Postman, Kimi, Claude Desktop, Asana, GitHub Desktop, Notion, Obsidian, Telegram, WhatsApp, Steam webhelper).
  - **Tier 2 (Ask User First):** Main web browsers (Edge, Chrome, Brave, Firefox, Vivaldi, Opera), open desktop AI sessions (OpenAI Codex / ChatGPT), and IDEs (VS Code, Cursor).
  - **Tier 3 (Strict Allowlist — NEVER Touch):** OS compositors/core (`dwm.exe`, `csrss.exe`, `explorer.exe`, `WindowServer`, Wayland/Xorg compositors, ChromeOS Ash), active AI coding agent/IDE host, AV/security UIs, games, and 3D/creative/video apps (Figma, Blender, Premiere, DaVinci, Photoshop, CAD).

### Phase 4 — Automated AI Platform, Model & n8n Optimization
Load [ai-tools-and-gpu-reclaim.md](./references/ai-tools-and-gpu-reclaim.md), [model-families-and-tuning.md](./references/model-families-and-tuning.md), and [n8n-local-ai.md](./references/n8n-local-ai.md) as applicable:
- Back up configs, stop overwriting GUI writers first, write BOM-free UTF-8, and never overwrite user persona/model preferences.
- Enable **FlashAttention**, **KV cache quantization** (`q8_0` default; `q4_0` extreme long context), **PagedAttention / RadixAttention / Prefix Caching**, optimal backend per OS, MoE selective expert offloading (`--n-cpu-moe` / `-ot "exps=CPU"`), family-matched sampling (`Min-P`/`DRY`/official `temp` & `top_k`), single-active-engine TTL hygiene (`3m–5m`), and zero-copy GGUF sharing (NTFS hard-links / APFS clones / POSIX hard-links).
- For **n8n**, align Docker `host.docker.internal` networking, PostgreSQL (Queue Mode) vs. SQLite (Regular Mode), `N8N_CONCURRENCY_PRODUCTION_LIMIT`, execution pruning, `N8N_DEFAULT_BINARY_DATA_MODE=filesystem`, `NODE_OPTIONS`, LLM timeouts, and `<think>`/GBNF separation.
- **Approved Superseded-Model Cleanup & Redirection:** Whenever the user approves removing a superseded older model, first unload it from VRAM, **automatically redirect every active tool referencing it** (`Hermes`, `Perplexity`, `Bionic`, `LM Studio`, `n8n` workflows, `Open WebUI`, `AnythingLLM`, and mode switchers) to the retained latest superseding model (preserving user overrides), then atomically delete the old model from **all** linked stores (Ollama + hard-linked LM Studio/Bionic folders + preset JSONs) and verify reclaimed disk GB and zero dangling references.
- **Automated Upstream Model Updates & Self-Healing Removal Sync:** For recurring background schedules, follow [model-families-and-tuning.md](./references/model-families-and-tuning.md) Section 4E: verify upstream same-tag OCI digests before pulling (auto-pulling only when idle and free disk ≥ 1.5× model size, then refreshing zero-copy hard-links/clones), **flag** brand-new major/minor releases for approval without auto-pulling, and automatically clean up + redirect referencing tools whenever a local model has been removed outside the agent.

### Phase 5 — Closed-Loop Verification & A/B Benchmarking
1. Parse modified JSON/YAML/INI configs, verify UTF-8 no-BOM, and probe HTTP health endpoints (`/api/tags`, `/v1/models`, `/healthz`).
2. Confirm physically free VRAM/UMA headroom and zero `Shared Usage` / swap / `zram` climb under load.
3. Run controlled Before vs. After tests (`llama-bench`, `lms load <indexed-path> --exact --estimate-only`, Ollama `/api/generate`, `mlx_lm`) and report Free VRAM, PP tok/s, TG tok/s, TTFT, and RED error status.

---

## Cross-Platform Quick Decision Matrix

| Platform | Primary Compute Backend | Critical Memory Ceiling Rule | Primary Audit Tools | #1 Bottleneck Pitfall |
| :--- | :--- | :--- | :--- | :--- |
| **Windows** | CUDA / ROCm / Vulkan / SYCL | Fit within *physically free* dedicated VRAM | `Get-Counter '\GPU Process Memory(*)'`, `GPU-Z`, `Process Lasso` | Silent WDDM Shared-RAM eviction (26 → 2 tok/s) |
| **macOS (Apple Silicon)** | **MLX** (preferred) or Metal (`llama.cpp`) | Default ~65–75% RAM cap; `sysctl iogpu.wired_limit_mb` (keep 4–8 GB free) | `macmon`, `asitop`, `memory_pressure`, `powermetrics` | Hitting default Metal cap or Rosetta x86 Python |
| **Linux** | CUDA / ROCm-HIP / SYCL / Vulkan | Dedicated VRAM + THP/NUMA affinity for hybrid RAM | `nvtop`, `nvidia-smi`, `amdgpu_top`, `intel_gpu_top`, `/proc/*/fdinfo` | Missing ReBAR, cross-NUMA traffic, or swap thrash |
| **ChromeOS (Crostini)** | **CPU SIMD** (AVX2 / NEON) | Fit model + KV strictly in uncompressed container RAM | `free -h`, `zramctl`, `lscpu`, `glxinfo -B` | `virgl`/`venus` lacks GGML compute; `zram` thrash |

---

## Automated QA & Portable Packaging

Run `scripts/validate-and-export.py` after any edit to verify all 7 QA gates and export a clean standalone portable bundle + `.zip`:

```bash
python3 scripts/validate-and-export.py --qa
python3 scripts/validate-and-export.py --export /path/to/export/local-ai-stack --zip
```
