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
> - **Systems Frameworks, Algorithms & Benchmarking:** [inference-methodology.md](#las-inference-methodology)
> - **Model-Family Architectures, Sampling, MoE & Lifecycle Supersession:** [model-families-and-tuning.md](#las-model-families-and-tuning)
> - **OS Hardware Audits, Observability & Kernel/Docker GPU Tuning:** [platform-tuning.md](#las-platform-tuning)
> - **AI Engine/Client Playbooks & Dynamic GPU Reclamation Catalog:** [ai-tools-and-gpu-reclaim.md](#las-ai-tools-and-gpu-reclaim)
> - **n8n Self-Hosted Local AI Setup & Optimization:** [n8n-local-ai.md](#las-n8n-local-ai)
> - **Multi-Agent Installation & Cloud-Sandbox Guide:** [agent-platforms.md](#las-agent-platforms)
> - *(Optional local-host overlay: if `references/local-host-profile.md` exists on disk alongside this skill and matches the current hostname/hardware, read it for machine-specific baselines; ignore it on all other devices.)*

---

## Multi-Agent & Cross-Device Portability Rules

This skill follows the open **Agent Skills (`agentskills.io`)** specification and runs identically across **Antigravity, OpenAI Codex, Grok Build, Claude Code, Cursor, Gemini CLI, GitHub Copilot**, and cloud/sandboxed agents:

1. **Zero Hardcoded Host Assumptions:** Never assume a GPU, CPU, drive letter, username, or OS from another machine. Always run **Phase 1** dynamically on the current device.
2. **Optional Host Overlay Gate:** Never hard-link a machine-specific host file. Read `references/local-host-profile.md` only when present on disk and matching the live machine.
3. **Cloud / Sandboxed Agent Fallback:** Without local shell access, use the OS audit snippets in [agent-platforms.md](#las-agent-platforms) to collect telemetry, then compute exact budgets, configs, and verification steps.
4. **Elevation & Antivirus Hygiene:** Check admin/`sudo` privileges cleanly before hardware/Device Manager/kernel edits; never bypass UAC or OS permissions. On Windows, avoid `Add-Type` C# P/Invoke in PowerShell scripts when `.NET` handles it natively, and use Python/Node for case-sensitive Chromium `Local State` JSON edits.

---

## Autonomous Optimization Workflow (Audit → Analyze → Reclaim → Optimize → Verify)

Whenever asked to audit, optimize, or troubleshoot local AI performance on any device, execute these five phases in order:

### Phase 1 — Hardware & Live Stack Audit
1. **Detect OS & Platform:** Identify Windows, macOS (Apple Silicon vs. Intel), Linux (distro + GPU driver stack), or ChromeOS (Crostini). Load [platform-tuning.md](#las-platform-tuning) for OS commands and observability tools (`macmon`, `nvtop`, `amdgpu_top`, `intel_gpu_top`).
2. **Collect Hardware Inventory:** CPU (physical vs. logical cores, P/E-core split, `AVX2`/`AVX-512`/`AMX`/`NEON`, NUMA), RAM (total, uncompressed free, swap/`zram`, UMA vs. discrete VRAM), GPU(s) (**active status** `ConfigManagerErrorCode = 0` / `Status = OK` on Windows or active `/dev/dri/renderD*` nodes on Linux, physically free VRAM / wired limit, backend, ReBAR, PCIe link), and storage (NVMe/SSD, filesystem).
3. **Audit Live Processes & Installed AI Stack:** Capture per-process VRAM usage and discover installed runtimes, clients, and orchestrators (`Ollama`, `LM Studio`, `Bionic`, `Hermes`, `Perplexity Local Inference`, `n8n`, `llama.cpp`, `ik_llama.cpp`, `mlx-lm`, `vLLM`, `SGLang`, `ExLlamaV2/V3`, `llama-swap`, `Jan`, `Open WebUI`, `AnythingLLM`), plus models via manifests/APIs (never stream-read multi-GB blobs on AV-monitored drives).
4. **Always-On Model Lifecycle & Supersession Audit:** Group all downloaded models across every local store by family lineage, parameter/VRAM tier, role/capability, and quantization using [model-families-and-tuning.md](#las-model-families-and-tuning). Flag any older model superseded by a newer downloaded release (without falsely flagging distinct VRAM tiers or specialized roles), list active tools referencing it, and ask the user whether to remove the older version and keep only the latest. Never auto-delete models without explicit user confirmation.

### Phase 2 — Theory-Driven Bottleneck & Capacity Analysis
Load [inference-methodology.md](#las-inference-methodology) (and [model-families-and-tuning.md](#las-model-families-and-tuning) when tuning specific models):
1. **USE & RED Scans:** Audit hardware **Utilization, Saturation, Errors** (USE) and API/workflow **Rate, Errors, Duration** (RED).
2. **Roofline, Amdahl, Gustafson & USL:** Separate compute-bound **Prefill (PP)** from memory-bandwidth-bound **Decode (TG)**, estimate $\text{tok/s}_{\max} \approx \text{BW}_{\text{mem}} / \text{Bytes}_{\text{active}}$, and avoid Universal Scalability Law retrograde contention (over-threading or excess multi-GPU/slot splitting).
3. **Exact Memory Budgeting:** Calculate `Weights + KV Cache + Compute Buffers` across MHA/GQA/MLA/Hybrid-SSM/Sliding-Window/MoE architectures and quant ladders (`Q8_0`, `Q5_K_M`, `Q4_K_M`, `IQ4_XS`, EXL3/QTIP, Unsloth Dynamic, MLX 4-bit), staying strictly below physically free VRAM / safe wired UMA so WDDM/swap/`zram` eviction never triggers.
4. **Concurrency & Thread Sizing:** Apply Little's Law ($L = \lambda W$) → `num_parallel=1`, `max_loaded_models=1` on consumer desktop GPUs (and match `n8n` `N8N_CONCURRENCY_PRODUCTION_LIMIT` strictly to available LLM VRAM slots); size CPU threads to physical P-cores minus 1–2 cores.

### Phase 3 — Dynamic VRAM Reclamation (iGPU Redirect First → Disable Fallback)
Load [ai-tools-and-gpu-reclaim.md](#las-ai-tools-and-gpu-reclaim) and execute the two-branch policy:
- **Branch A — Active iGPU Available** *(verified `ConfigManagerErrorCode = 0` / `Status = OK` on Windows or dual `/dev/dri/renderD*` on Linux; skip on Apple Silicon UMA)*: Redirect desktop, browser, and Electron apps to the **iGPU** (`GpuPreference=1;` or `SpecificAdapter=...;GpuPreference=1073741824;` on Windows; `DRI_PRIME=0` / `MESA_VK_DEVICE_SELECT` on Linux), re-enable hardware acceleration on routed apps if disabled, and pin AI engines + `llama-server` binaries to the discrete GPU (`GpuPreference=2;`). **Verify live GPU LUID / DRM routing**; fall back to Branch B for any app ignoring iGPU routing.
- **Branch B — No Active iGPU Available** *(single dGPU or disabled iGPU such as Windows `Code 22: CM_PROB_DISABLED`)*: Fall back to 3-tier hardware-acceleration disabling (and report any disabled physical iGPU):
  - **Tier 1 (Auto-Disable):** Background chat, Electron & utility apps (Discord, Slack, Teams, Spotify, Bitwarden, WebCatalog/Photon, Zoho Mail, Postman, Kimi, Claude Desktop, Asana, GitHub Desktop, Notion, Obsidian, Telegram, WhatsApp, Steam webhelper).
  - **Tier 2 (Ask User First):** Main web browsers (Edge, Chrome, Brave, Firefox, Vivaldi, Opera), open desktop AI sessions (OpenAI Codex / ChatGPT), and IDEs (VS Code, Cursor).
  - **Tier 3 (Strict Allowlist — NEVER Touch):** OS compositors/core (`dwm.exe`, `csrss.exe`, `explorer.exe`, `WindowServer`, Wayland/Xorg compositors, ChromeOS Ash), active AI coding agent/IDE host, AV/security UIs, games, and 3D/creative/video apps (Figma, Blender, Premiere, DaVinci, Photoshop, CAD).

### Phase 4 — Automated AI Platform, Model & n8n Optimization
Load [ai-tools-and-gpu-reclaim.md](#las-ai-tools-and-gpu-reclaim), [model-families-and-tuning.md](#las-model-families-and-tuning), and [n8n-local-ai.md](#las-n8n-local-ai) as applicable:
- Back up configs, stop overwriting GUI writers first, write BOM-free UTF-8, and never overwrite user persona/model preferences.
- Enable **FlashAttention**, **KV cache quantization** (`q8_0` default; `q4_0` extreme long context), **PagedAttention / RadixAttention / Prefix Caching**, optimal backend per OS, MoE selective expert offloading (`--n-cpu-moe` / `-ot "exps=CPU"`), family-matched sampling (`Min-P`/`DRY`/official `temp` & `top_k`), single-active-engine TTL hygiene (`3m–5m`), and zero-copy GGUF sharing (NTFS hard-links / APFS clones / POSIX hard-links).
- For **n8n**, align Docker `host.docker.internal` networking, PostgreSQL (Queue Mode) vs. SQLite (Regular Mode), `N8N_CONCURRENCY_PRODUCTION_LIMIT`, execution pruning, `N8N_DEFAULT_BINARY_DATA_MODE=filesystem`, `NODE_OPTIONS`, LLM timeouts, and `<think>`/GBNF separation.
- **Approved Superseded-Model Cleanup & Redirection:** Whenever the user approves removing a superseded older model, first unload it from VRAM, **automatically redirect every active tool referencing it** (`Hermes`, `Perplexity`, `Bionic`, `LM Studio`, `n8n` workflows, `Open WebUI`, `AnythingLLM`, and mode switchers) to the retained latest superseding model (preserving user overrides), then atomically delete the old model from **all** linked stores (Ollama + hard-linked LM Studio/Bionic folders + preset JSONs) and verify reclaimed disk GB and zero dangling references.
- **Automated Upstream Model Updates & Self-Healing Removal Sync:** For recurring background schedules, follow [model-families-and-tuning.md](#las-model-families-and-tuning) Section 4E: verify upstream same-tag OCI digests before pulling (auto-pulling only when idle and free disk ≥ 1.5× model size, then refreshing zero-copy hard-links/clones), **flag** brand-new major/minor releases for approval without auto-pulling, and automatically clean up + redirect referencing tools whenever a local model has been removed outside the agent.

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


<!-- Portable references -->

The reference manuals follow inline. Use the packaged edition for the optional QA and export script. Host overlays and scheduled sync helpers stay local.

<a id="las-agent-platforms"></a>

# Multi-Agent Installation, Discovery & Cloud-Sandbox Guide

Deployment paths, cross-platform agent compatibility, and cloud-agent audit prompts for running `local-ai-stack` universally on any device or AI agent platform.

---

## 1. Universal Agent Skills Discovery Paths

`local-ai-stack` conforms strictly to the **Agent Skills open specification (`agentskills.io`)** (`name <= 64 chars`, `description <= 1024 chars`, `compatibility <= 500 chars`, UTF-8 without BOM, LF line endings, self-contained relative links).

| AI Agent Platform | Repo-Local Discovery Path (Preferred for Teams) | Global User Discovery Path | Notes |
| :--- | :--- | :--- | :--- |
| **Antigravity** | `.agents/skills/local-ai-stack/SKILL.md` | `~/.gemini/config/skills/local-ai-stack/SKILL.md` | Progressive disclosure; supports optional `hooks.json` `SessionStart` sync on local machines |
| **OpenAI Codex** | `.agents/skills/local-ai-stack/SKILL.md` | `~/.codex/skills/local-ai-stack/SKILL.md` | Reads standard `SKILL.md` frontmatter and linked `./references/*.md` on demand |
| **Grok Build** | `.grok/skills/local-ai-stack/SKILL.md` or `.agents/skills/local-ai-stack/SKILL.md` | `~/.grok/skills/local-ai-stack/SKILL.md` | Also scans `.codex/skills/`, `.claude/skills/`, and `.cursor/skills/` automatically |
| **Claude Code** | `.claude/skills/local-ai-stack/SKILL.md` | `~/.claude/skills/local-ai-stack/SKILL.md` | Standard `SKILL.md` progressive disclosure |
| **Cursor** | `.cursor/skills/local-ai-stack/SKILL.md` | `~/.cursor/skills/local-ai-stack/SKILL.md` | Works alongside `.cursor/rules/` |
| **Gemini CLI** | `.gemini/skills/local-ai-stack/SKILL.md` | `~/.gemini/skills/local-ai-stack/SKILL.md` | Standard `SKILL.md` discovery |
| **GitHub Copilot / Other Agents** | `.agents/skills/local-ai-stack/SKILL.md` or `.github/skills/local-ai-stack/SKILL.md` | Platform-specific skills folder or uploaded project bundle | Paste `SKILL.md` + relevant reference module if the platform only accepts flat custom instructions |

*Tip:* Placing the portable folder at `.agents/skills/local-ai-stack/` inside any Git repository makes it discoverable automatically by **Antigravity, OpenAI Codex, Grok Build**, and other Agent Skills-compliant tools from a single copy.

---

## 2. Cloud / Sandboxed Agent Protocol (No Direct Local Shell)

When running `local-ai-stack` inside a **cloud agent** (e.g., Codex Cloud, Grok Cloud, Claude Web, ChatGPT Projects) that cannot run commands directly on the user's computer:

1. **Ask the user which OS they are on** (Windows, macOS, Linux, ChromeOS) and give them the matching **read-only Phase 1 Audit snippet** below to paste back:
   - **Windows (PowerShell):**
     ```powershell
     Get-CimInstance Win32_Processor | Select Name,NumberOfCores,NumberOfLogicalProcessors
     Get-CimInstance Win32_ComputerSystem | Select @{N='RAM_GB';E={[math]::Round($_.TotalPhysicalMemory/1GB,2)}}
     Get-CimInstance Win32_VideoController | Select Name,Status,ConfigManagerErrorCode,DriverVersion
     (Get-Counter '\GPU Adapter Memory(*)\Dedicated Usage','\GPU Adapter Memory(*)\Shared Usage').CounterSamples | ? CookedValue -gt 1MB | Select InstanceName,@{N='MB';E={[math]::Round($_.CookedValue/1MB,1)}}
     ```
   - **macOS (Terminal):**
     ```bash
     sysctl -n machdep.cpu.brand_string; sysctl hw.physicalcpu hw.perflevel0.physicalcpu hw.memsize iogpu.wired_limit_mb 2>/dev/null; memory_pressure | head -n 10
     ```
   - **Linux (Terminal):**
     ```bash
     lscpu | grep -E "Model name|Core|Thread|NUMA|Flags"; free -h; ls /dev/dri/renderD* 2>/dev/null; lspci -vv | grep -A 12 -E "VGA|3D" | grep -E "VGA|3D|LnkSta:|Memory at"; nvidia-smi 2>/dev/null || rocm-smi --showmeminfo vram 2>/dev/null
     ```
   - **ChromeOS (Crostini Terminal):**
     ```bash
     lscpu | grep -E "Architecture|Model name|CPU\(s\)|Flags"; free -h; zramctl 2>/dev/null || cat /proc/swaps; glxinfo -B 2>/dev/null | grep -E "Device|OpenGL renderer"
     ```
2. **Analyze the pasted telemetry** using [inference-methodology.md](#las-inference-methodology) (Roofline, USE, Amdahl, Little's Law, KV-cache math) and [platform-tuning.md](#las-platform-tuning).
3. **Output exact, copy-ready commands and BOM-free JSON/YAML diffs** tailored to the user's hardware, explicitly separating:
   - Active iGPU redirection (Branch A) vs. 3-tier hardware-acceleration disable fallback (Branch B),
   - Per-tool config patches from [ai-tools-and-gpu-reclaim.md](#las-ai-tools-and-gpu-reclaim),
   - Before-vs.-After verification & benchmark commands.

---

## 3. Clean Portable Packaging & Reupload Workflow

Always separate the **Universal Portable Core** from any optional machine-local files before uploading to a cloud agent or copying to another device:

- **Universal Portable Core (upload/share these 8 files):**
  - `SKILL.md`
  - `references/inference-methodology.md`
  - `references/model-families-and-tuning.md`
  - `references/platform-tuning.md`
  - `references/ai-tools-and-gpu-reclaim.md`
  - `references/n8n-local-ai.md`
  - `references/agent-platforms.md`
  - `scripts/validate-and-export.py`
- **Optional Local Host Overlay (keep machine-local; omit when sharing):**
  - `references/local-host-profile.md` (machine-specific hardware baseline & auto-synced inventory)
  - Machine-specific inventory sync scripts or local OS lifecycle hooks

Run the cross-platform Python validator and exporter to run all 7 QA checks and build a verified standalone bundle + `.zip`:

```bash
python3 scripts/validate-and-export.py --qa
python3 scripts/validate-and-export.py --export ./dist/local-ai-stack --zip
```


<a id="las-ai-tools-and-gpu-reclaim"></a>

# Local AI Tool Optimization Playbooks & 3-Tier GPU Reclamation Catalog

Cross-platform configuration maps for 11 local AI engines/clients plus verified procedures for reclaiming VRAM from GPU-accelerated apps across **Windows, macOS, Linux, and ChromeOS**.

---

## Part A — Local AI Platforms & Tools Optimization

### General Principles Across All Tools
- **Single-Engine Discipline:** Run one active inference server at a time on constrained GPUs/UMA. Unload idle engines (`keep_alive: 0` or `lms unload --all`) before switching.
- **Short Idle TTLs:** Set `3m–5m` unload timeouts so VRAM returns quickly to the OS or another tool.
- **Preserve User Persona Preferences:** Never overwrite the user's chosen default model, `reasoning_effort`, system prompts, or approval policies unless explicitly asked.
- **Stop-Before-Edit Safety:** Quit GUI apps that flush cached state on exit (Bionic, Perplexity, LM Studio GUI, Discord, Spotify) before editing their JSON/prefs files; write **UTF-8 without BOM**.

---

### 1. Ollama
- **Core Optimization Env Vars:**
  - `OLLAMA_FLASH_ATTENTION=1` — Enables FlashAttention (required for KV quant).
  - `OLLAMA_KV_CACHE_TYPE=q8_0` — Halves KV cache VRAM with near-lossless accuracy (`q4_0` only for extreme context budgets).
  - `OLLAMA_MAX_LOADED_MODELS=1` — Prevents dual-model VRAM contention.
  - `OLLAMA_NUM_PARALLEL=1` — Single-user lowest latency & 1× KV footprint (Little's Law).
  - `OLLAMA_KEEP_ALIVE=3m` — Frees VRAM promptly when idle.
  - `OLLAMA_CONTEXT_LENGTH=<safe_ctx>` — Overrides default context globally when needed (e.g., `8192` or `16384`).
  - `OLLAMA_GPU_OVERHEAD=<bytes>` — Reserves safety margin on discrete GPUs (e.g., `536870912` for 512 MiB).
  - `OLLAMA_SCHED_SPREAD=1` — Use *only* on multi-GPU rigs to balance layers across cards (keep `0` on single GPU).
  - `LLAMA_ARG_THREADS=<phys_cores_minus_1_to_2>` & `LLAMA_ARG_FIT_TARGET=<MiB>` — Fine-tunes CPU threads and VRAM target margin.
  - `OLLAMA_MODELS=<fast_ssd_path>` — Places blobs/manifests on fastest NVMe/SSD.
- **Persistence by OS:**
  - **Windows:** Persist via User Environment (`[Environment]::SetEnvironmentVariable($k,$v,'User')`), broadcast `WM_SETTINGCHANGE`, restart `ollama app.exe` via `explorer.exe`. **Probe via HTTP** `GET http://127.0.0.1:11434/api/tags` or `/api/ps` (never run `ollama ps` when stopped inside a shell job).
  - **macOS:** `launchctl setenv KEY VALUE` (or persistent `~/Library/LaunchAgents/*.plist` for GUI app) and restart Ollama.
  - **Linux:** `sudo systemctl edit ollama` → add `Environment="KEY=VALUE"` under `[Service]`, then `daemon-reload && restart ollama`.
  - **ChromeOS (Crostini):** Export in `~/.bashrc` / `~/.profile` or Crostini `systemd` unit override.

### 2. LM Studio & Bionic
- **Config Paths:**
  - **Windows:** `%USERPROFILE%\.lmstudio\` (`settings.json`, `.internal\backend-preferences-v2.json`, `.internal\user-concrete-model-default-config\...`) and `%USERPROFILE%\.lmstudio\apps\bionic\` (`settings.json`, `external-api-models.json`, `.internal\user-concrete-model-default-config\...`).
  - **macOS / Linux:** `~/.lmstudio/` (same internal layout).
- **Optimal Settings:**
  - Global: `autoLoadBundledLLM: false`, `jitModelTTL.ttlSeconds: 300`, `defaultContextLength` matched to hardware tier, `enableLocalService: true` when serving Perplexity/clients (`lms server start --port 1234`, omit `--cors` unless a browser frontend requires it).
  - Runtime Backend: Apple Silicon → **MLX** (preferred) / Metal; NVIDIA → **CUDA**; AMD → **ROCm** or **Vulkan**; Intel Arc → **Vulkan**.
  - Per-Model Concrete Default Presets: `llm.load.llama.autoFit: false`, `llm.load.flashAttention: true`, `llm.load.llama.kCacheQuantizationType: { "checked": true, "value": "q8_0" }`, `llm.load.llama.vCacheQuantizationType: { "checked": true, "value": "q8_0" }`, `llm.load.offloadKVCacheToGpu: true`, `llm.load.numParallelSessions: 1`, `operation.fields.llm.prediction.llama.cpuThreads: <P-cores - 1..2>`, and size-tiered `offloadRatio` verified via `lms load <indexed-path> --exact --estimate-only` (use `--exact` to avoid interactive prompts when similar model keys exist).
  - **Bionic:** Stop `Bionic` before editing `settings.json`; register Ollama endpoints in `external-api-models.json` (`apiStyle: "chatCompletions"`, `baseUrl: "http://127.0.0.1:11434/v1"`).

### 3. Hermes
- **Config Paths:** `%LOCALAPPDATA%\hermes\config.yaml` (Windows) / `~/.hermes/config.yaml` (macOS/Linux).
- **Critical Tuning Rules:**
  - Pin `model.context_length: 65536` and `model.ollama_num_ctx: 65536` when backing onto Ollama (satisfies Hermes's **64,000-token minimum floor** without requesting GGUF max 262,144 tokens on every turn).
  - Never overwrite user `model.default`, `agent.reasoning_effort`, `delegation.reasoning_effort`, or `approvals.mode`.
  - On Windows, launch `Hermes.exe` non-elevated via `explorer.exe` to prevent `client_elevated` gateway errors. Validate YAML via bundled Python (`hermes_cli.config.load_config()`).

### 4. Perplexity Desktop Local Inference
- **Config Path:** `%USERPROFILE%\.perplexity\profiles\default\user-settings.json` (Windows) / `~/Library/Application Support/Perplexity/` or `~/.perplexity/` (macOS).
- **Tuning Rules:**
  - Point `values.inference_base_url` to your primary local OpenAI-compatible server (e.g., LM Studio `http://127.0.0.1:1234/v1` or Ollama `http://127.0.0.1:11434/v1`), set `inference_model` and `inference_vision_enabled` accurately.
  - Stop both `Perplexity` and `perplexity-rpc-server` before editing; discover its exact MSIX AppID dynamically on Windows via `Get-StartApps | Where-Object Name -eq 'Perplexity'` and relaunch via `explorer.exe "shell:AppsFolder\<AppID>"`.
  - **VRAM Note:** Perplexity's bundled `EmbeddingGemma 2` (`llama-server`) consumes ~1–2 GB VRAM while awake (sleeps after 5 min idle). Account for it in free-VRAM budgets.

### 5. `llama.cpp` (`llama-server` & `llama-bench`)
- **Optimal Server Template:**
  ```bash
  llama-server -m <model.gguf> -ngl <layers_or_999> -fa on \
    -ctk q8_0 -ctv q8_0 -c <safe_ctx> -t <phys_threads> \
    -b 2048 -ub 512 --parallel 1 --cache-reuse 256 \
    --host 127.0.0.1 --port 8080
  ```
- Drop `-ub 256` on ≤ 6 GB GPUs if compute buffers peak; add `-md <draft.gguf>` for speculative decoding if both models fit 100% in VRAM/UMA.
- **MoE Expert Offloading:** Keep attention/KV in VRAM and spill routed experts to system RAM via `--n-cpu-moe <N>` (or `-ot "\.ffn_.*_exps\.=CPU"`, optional `--moe-cache-mib <MiB>`).
- **`ik_llama.cpp` & `llama-swap`:** Use **`ik_llama.cpp`** for aggressive low-bit IQ/KS hybrid CPU-GPU quantization research, and **`llama-swap`** as an OpenAI-compatible proxy that dynamically swaps models on demand without wasting VRAM on idle servers.

### 6. Apple MLX (`mlx-lm`)
- Native Apple Silicon server: `mlx_lm.server --model <mlx-community/model-4bit> --port 8080`.
- Prefer 4-bit MLX quants (`mlx-community/*-4bit`); combine with `sudo sysctl iogpu.wired_limit_mb=<safe_MB>` on large models; verify `platform.machine() == 'arm64'`.

### 7. vLLM, SGLang & ExLlamaV2/V3 (`tabbyAPI`)
- **vLLM (Linux CUDA / ROCm):** Config root `~/.config/vllm` (`VLLM_CONFIG_ROOT`); use `--gpu-memory-utilization 0.88`, `--max-model-len <safe_ctx>`, `--enable-prefix-caching`, `--enable-chunked-prefill`, `--quantization fp8|awq|gptq`, `--enforce-eager` only when debugging CUDA graphs.
- **SGLang (CUDA / ROCm):** High-throughput serving with **RadixAttention** automatic prefix-tree KV reuse and fast compressed finite-state structured JSON decoding—ideal behind multi-turn agent loops and n8n workflows.
- **ExLlamaV2 / ExLlamaV3 (`tabbyAPI`, CUDA):** Fastest consumer NVIDIA single-user engine; **ExLlamaV3 (EXL3 / QTIP)** supports fractional bitrates (e.g., `3.25 bpw`) to pack models tightly into exact VRAM budgets.

### 8. n8n, Jan, Open WebUI & AnythingLLM
- **n8n (Self-Hosted AI Workflow Orchestrator):** See dedicated playbook [n8n-local-ai.md](#las-n8n-local-ai) for Docker/Node setup, `host.docker.internal` bridging, Queue Mode vs. SQLite, concurrency-to-VRAM caps, pruning, binary `filesystem` mode, Qdrant RAG, and GBNF/`<think>` rules.
- **Jan:** Inspect live config (`%APPDATA%\Jan\data\` / `~/jan/` / `~/.config/Jan/`) before editing; match `ngl`, `ctx_len`, `cpu_threads`, and FlashAttention to hardware tier.
- **Open WebUI:** Set `OLLAMA_BASE_URL` / `OPENAI_API_BASE_URL`, cap RAG `CHUNKING_STRATEGY` & embedding batch size to prevent simultaneous LLM + embedding OOM.
- **AnythingLLM:** Set `STORAGE_DIR`, `LLM_PROVIDER` (`ollama`/`lmstudio`), align `EMBEDDING_MODEL_MAX_CHUNK_LENGTH` with embedding model context, and verify CPU AVX2 support for local LanceDB vector queries.

### Zero-Copy Model Sharing Across Engines
Avoid duplicating multi-GB GGUF files between Ollama, LM Studio, Bionic, `llama.cpp`, and Jan:
- **Windows (NTFS, same drive):** `New-Item -ItemType HardLink -Path "<dst.gguf>" -Target "<src_blob>"` (verify via `fsutil hardlink list`).
- **macOS (APFS):** `cp -c "<src>" "<dst>"` (copy-on-write clone) or `ln "<src>" "<dst>"`.
- **Linux / ChromeOS Crostini (ext4/XFS/Btrfs):** `ln "<src>" "<dst>"` or `cp --reflink=auto "<src>" "<dst>"`.

---

## Part B — Dynamic VRAM Reclamation (iGPU Redirect First → 3-Tier Disable Fallback)

Always run the OS hardware & per-process VRAM audit from [platform-tuning.md](#las-platform-tuning) **first** to check both (1) whether an active iGPU is present alongside a discrete AI GPU and (2) which processes actually consume dGPU VRAM.

### Dynamic Decision Rule
1. **If an active iGPU + discrete AI GPU pair is verified (`Status = OK` / `ConfigManagerErrorCode = 0` on Windows; dual `/dev/dri/renderD*` on Linux):**
   - **Prefer iGPU Redirection** over disabling hardware acceleration so video/WebGL/UI stay hardware-accelerated while consuming **~0 MB of discrete AI VRAM**:
     - **Windows:** Write `GpuPreference=1;` (*Power saving / iGPU*)—or `SpecificAdapter=<VEN>&<DEV>&<SUBSYS>;GpuPreference=1073741824;`—under `HKCU\Software\Microsoft\DirectX\UserGpuPreferences` for Win32 `.exe` paths and MSIX AUMIDs (`Get-StartApps`). Pin AI engines (`ollama.exe`, `LM Studio.exe`, `Bionic.exe`, and `llama-server.exe` backends) to `GpuPreference=2;`. **Verify live LUID routing** after launching the app; once confirmed, re-enable hardware acceleration on any routed apps where it had been disabled so they use the iGPU smoothly.
     - **Linux:** Prepend `env DRI_PRIME=0` (or `MESA_VK_DEVICE_SELECT=<igpu_id>`) on `Exec=` inside `~/.local/share/applications/<app>.desktop`; pin AI engines to the discrete GPU.
     - **macOS:** Apple Silicon uses Unified Memory (skip iGPU redirect); legacy dual-GPU Intel Macs can prefer integrated graphics (`sudo pmset -a gpuswitch 0`).
2. **If NO active iGPU is available** *(single discrete GPU, or iGPU disabled in Device Manager/BIOS such as Windows `Code 22: CM_PROB_DISABLED`)* — or if live LUID testing proves an app ignores iGPU preference:
   - **Fall back to disabling GPU hardware acceleration** following the 3-tier guardrails below (and inform the user if a physical iGPU is disabled so they can opt to re-enable it).

### Safe Reclamation Procedure (All Tiers)
1. **Stop the target app cleanly** (all helper/renderer/tray processes) so it does not overwrite config edits on exit.
2. **Back up the config file** (`<file>.bak`) before patching.
3. **Patch native setting or launcher flag** (write JSON as UTF-8 **without BOM**; for large case-sensitive Chromium `Local State` files on Windows, use Python `json` or Node.js—never PowerShell 5.1 `ConvertFrom-Json`).
4. **Relaunch detached & non-elevated** (`explorer.exe` on Windows, `open -a` on macOS, background desktop launch on Linux).
5. **Re-measure physically free VRAM** (and confirm 0 MB dGPU allocation on the target process) and report the delta.

---

### Tier 1 — Auto-Disable (Background Chat, Electron & Utility Apps)

Automatically disable GPU hardware acceleration on these apps when detected running or consuming VRAM:

| App | Windows Config / Method | macOS Config / Method | Linux & ChromeOS Crostini Config / Method | Setting / Flag |
| :--- | :--- | :--- | :--- | :--- |
| **Discord** | `%APPDATA%\discord\settings.json` | `~/Library/Application Support/discord/settings.json` | `~/.config/discord/settings.json` | `"ENABLE_HARDWARE_ACCELERATION": false` (legacy: `"enableHardwareAcceleration": false`) |
| **Spotify** | `%APPDATA%\Spotify\prefs` (Win32) or `%LOCALAPPDATA%\Packages\SpotifyAB.SpotifyMusic_*\LocalState\Spotify\prefs` + `Users\<user>\prefs` (MSIX) | `~/Library/Application Support/Spotify/prefs` | `~/.config/spotify/prefs` | `ui.hardware_acceleration=false` |
| **Bitwarden** | `%APPDATA%\Bitwarden\data.json` (+ shortcut `--disable-gpu`) | `~/Library/Application Support/Bitwarden/data.json` | `~/.config/Bitwarden/data.json` + `.desktop` `--disable-gpu` | `"global_desktopSettings_hardwareAcceleration": false` / `--disable-gpu` |
| **Zoho Mail / Postman** | Zoho: `%APPDATA%\Zoho Mail - Desktop\app-preferences.json`; Postman: User env var + shortcut | Native app prefs / launch flag | `~/.config/...` / `.desktop` | Zoho: `"disableGPU": true` (+ `--disable-gpu`); Postman: `POSTMAN_DISABLE_GPU=true` (+ `--disable-gpu`) |
| **Slack** | `%APPDATA%\Slack\storage\` / shortcut `--disable-gpu` | `~/Library/Application Support/Slack/` / wrapper `--disable-gpu` | `~/.local/share/applications/slack.desktop` | `--disable-gpu` (or Preferences → Advanced → Hardware acceleration off) |
| **Microsoft Teams** | `%LOCALAPPDATA%\Packages\MSTeams_*\LocalCache\Microsoft\MSTeams\settings.json` (discover via `Get-AppxPackage MSTeams`) or shortcut `--disable-gpu` | `~/Library/Group Containers/UBF8T346G9.com.microsoft.teams/` / `--disable-gpu` | `.desktop` / PWA | `"disableGpu": true` or `--disable-gpu` |
| **WebCatalog / Photon / Standalone AI Wrappers** (Qwen, Gemini, etc.) | App `.lnk` shortcuts (`Desktop`, `Start Menu`, `Startup`) + Electron app prefs | App wrapper / launch command `--disable-gpu` | `~/.local/share/applications/*.desktop` (`Exec=... --disable-gpu`) | Append `--disable-gpu` (and `--disable-gpu-compositing` if needed) |
| **Obsidian / Notion / Telegram / WhatsApp / Steam Webhelper** | Shortcut Target `--disable-gpu`; Steam: Settings → Interface → disable GPU accelerated rendering in web views | Launch wrapper `--disable-gpu` / in-app toggle | `~/.local/share/applications/<app>.desktop` (`Exec=... --disable-gpu`) or `~/.config/electron-flags.conf` | `--disable-gpu` |

*Linux tip:* Copy system `.desktop` files from `/usr/share/applications/<app>.desktop` into `~/.local/share/applications/` before appending `--disable-gpu` to `Exec=` so OS package updates do not revert the change.

---

### Tier 2 — Ask User First (Main Web Browsers & Dev IDEs)

**MANDATORY GATE:** Never modify Tier-2 apps silently. Always ask the user first—noting that disabling GPU acceleration frees 300 MB–1.5 GB+ VRAM but shifts YouTube/video decode and WebGL onto CPU. Apply **only** after explicit confirmation:

| App | Windows Path | macOS Path | Linux Path | Verified Config Key / Flag |
| :--- | :--- | :--- | :--- | :--- |
| **Google Chrome** | `%LOCALAPPDATA%\Google\Chrome\User Data\Local State` | `~/Library/Application Support/Google/Chrome/Local State` | `~/.config/google-chrome/Local State` | `"hardware_acceleration_mode": { "enabled": false }` (or policy `HardwareAccelerationModeEnabled=0`) |
| **Microsoft Edge** | `%LOCALAPPDATA%\Microsoft\Edge\User Data\Local State` | `~/Library/Application Support/Microsoft Edge/Local State` | `~/.config/microsoft-edge/Local State` | `"hardware_acceleration_mode": { "enabled": false }` (or policy `HardwareAccelerationModeEnabled=0`) |
| **Brave / Vivaldi / Opera** | `%LOCALAPPDATA%\<Vendor>\...\User Data\Local State` | `~/Library/Application Support/<Vendor>/.../Local State` | `~/.config/<vendor>/Local State` | `"hardware_acceleration_mode": { "enabled": false }` |
| **Mozilla Firefox** | `%APPDATA%\Mozilla\Firefox\Profiles\<prof>\prefs.js` | `~/Library/Application Support/Firefox/Profiles/<prof>/prefs.js` | `~/.mozilla/firefox/<prof>/prefs.js` | `user_pref("layers.acceleration.disabled", true);` (or enterprise `policies.json`) |
| **OpenAI.Codex / ChatGPT Desktop** | `%APPDATA%\Codex\web\Codex\Local State` (MSIX AUMID `OpenAI.Codex_*!App`) | `~/Library/Application Support/...` | `~/.config/...` | `"hardware_acceleration_mode": { "enabled": false }` (ask first if an active window/coding session is open) |
| **VS Code / Cursor** | `%USERPROFILE%\.vscode\argv.json` (or `.cursor\argv.json`) | `~/.vscode/argv.json` (or `~/.cursor/argv.json`) | `~/.vscode/argv.json` | `"disable-hardware-acceleration": true` |

*ChromeOS note:* **Never** disable hardware acceleration on the host ChromeOS Ash browser. Only apply Tier-2 rules (after asking) to secondary browsers or VS Code installed inside the Crostini Linux container.

---

### Tier 3 — Strict Allowlist (NEVER Touch)

Never disable GPU hardware acceleration or kill GPU processes for:
- **OS Core & Display Compositors:** Windows (`dwm.exe`, `csrss.exe`, `explorer.exe`, `ShellExperienceHost`, `StartMenuExperienceHost`), macOS (`WindowServer`, `Dock`, `Finder`), Linux (`Xorg`, `kwin_wayland`, `gnome-shell`/`mutter`, `sway`, `hyprland`, `wlroots`), ChromeOS (`Ash` compositor / `chrome` host UI).
- **Active AI Coding Agent / IDE Host:** Never alter or terminate the active AI coding agent/IDE host itself (Antigravity, OpenAI Codex, Grok Build, Claude Code, Cursor, Windsurf, etc.).
- **Games & Active Creative / 3D / Video Workloads:** Steam/Epic game executables, Figma, Blender, DaVinci Resolve, Adobe Premiere/After Effects/Photoshop, OBS Studio, CAD/CAM suites, and active WebGL/GPU dev sessions.


<a id="las-inference-methodology"></a>

# Local LLM Inference Performance Methodology & Theory

Quantitative frameworks, memory equations, and controlled benchmarking procedures for diagnosing bottlenecks and sizing local AI configurations on any hardware.

---

## 1. The Roofline Model & Arithmetic Intensity

The **Roofline Model** bounds execution throughput by two physical ceilings: peak compute ($\text{FLOP/s}$) and memory bandwidth ($\text{GB/s}$), bridged by **Arithmetic Intensity** ($I$):

$$I = \frac{\text{Total FLOPs}}{\text{Total Bytes Transferred from Memory}}$$

LLM inference splits into two opposite regimes:

| Inference Phase | Mechanics | Arithmetic Intensity ($I$) | Bottleneck Regime | Primary Tuning Levers |
| :--- | :--- | :--- | :--- | :--- |
| **Prefill (PP — Prompt Processing)** | Evaluates all prompt tokens in parallel via GEMM | **High** (weights reused across prompt batch) | **Compute-bound** | FlashAttention, GPU backend (`CUDA`/`MLX`/`ROCm`/`Vulkan`), `n_batch`/`n_ubatch`, prompt caching |
| **Decode (TG — Token Generation)** | Autoregressive, 1 token per forward pass (GEMV) | **Very Low** (~1–2 FLOPs/byte at batch=1) | **Memory-bandwidth-bound** | Weight quantization, keeping 100% of weights in highest-bandwidth memory (GDDR/HBM/UMA), KV cache quant, speculative decoding |

### Theoretical Decode Speed Ceiling

For a single active sequence (batch = 1), every generated token reads all **active** model weights plus the active KV cache once from memory:

$$\text{tok/s}_{\max} \approx \frac{\text{Effective Memory Bandwidth (GB/s)}}{\text{Active Weight Footprint (GB)} + \text{Active KV Read Footprint (GB)}}$$

*Practical realization is typically **65%–85%** of theoretical peak bandwidth due to kernel overhead and non-contiguous reads.*

**Why memory placement dominates everything:**
- **GDDR6 / GDDR6X / HBM / Apple Silicon Pro-Max UMA:** 180–1,000+ GB/s → a 3.1 GB 4B model yields **~25–150+ tok/s**.
- **Dual-channel DDR4/DDR5 system RAM:** 30–90 GB/s → CPU-only or spilled layers drop sharply.
- **Windows WDDM Shared-RAM eviction over PCIe (no ReBAR):** ~6–12 GB/s effective → collapses a 26 tok/s GPU decode down to **~1.9–2.4 tok/s** (~10–13× loss).
- **Disk swap / ChromeOS `zram` thrashing:** < 1–3 GB/s + CPU compression stalls → **< 0.5 tok/s** and UI freezes.

---

## 2. Systems Observability: USE Method & RED Method

Use **Brendan Gregg's USE Method** for physical hardware resources and **Tom Wilkie's RED Method** for inference APIs and workflow orchestrators (Ollama, vLLM, LM Studio, n8n):

- **RED Method (Service Layer):**
  - **Rate:** Requests/sec and output tokens/sec (PP & TG).
  - **Errors:** CUDA/Vulkan OOMs, HTTP 5xx, `ETIMEDOUT` on cold loads, malformed tool-call JSON.
  - **Duration:** Latency distribution—**TTFT** (Time to First Token), **TPOT** (Time Per Output Token), and P95/P99 tail latency under queuing.

Before changing hardware settings, scan **U**tilization, **S**aturation, and **E**rrors across every physical resource:

| Resource | Utilization (Busy %) | Saturation (Queueing / Spill) | Errors (Faults / Drops) | Actionable Fix |
| :--- | :--- | :--- | :--- | :--- |
| **GPU Compute** | Shader / Tensor / Matrix core % during PP & TG | Command queue stalls, low TG util despite high memory clock | CUDA/HIP/Vulkan OOM, TDR driver resets, kernel fallback | Verify native GPU backend (`CUDA`/`MLX`/`ROCm`/`Vulkan`), enable FlashAttention |
| **Dedicated VRAM / Wired UMA** | Physically allocated bytes / Total capacity | **WDDM Shared Usage > 0**, macOS compressed/swapped UMA, partial CPU spill | Allocation failure, silent host-RAM paging | Reclaim Tier-1 background apps, quantize KV (`q8_0`), lower context or offload ratio strictly under free VRAM |
| **System RAM / Swap / `zram`** | Resident RSS / Uncompressed RAM | Page-ins/outs, `zram` compression spike, `memory_pressure` yellow/red | OOM killer (`dmesg`), system hang | Close heavy tabs/apps, pick smaller quant (`Q4_K_M`/`IQ4_XS`), lower `OLLAMA_KEEP_ALIVE` |
| **PCIe / Interconnect** | H2D/D2H bandwidth during load & hybrid layers | Frequent CPU↔GPU tensor copies per token, ASPM wake latency | PCIe link downgrade (x1/Gen2), AER retries | Fit 100% on GPU if possible, enable ReBAR/Above 4G, disable PCIe ASPM, bind NUMA node |
| **Physical CPU Cores** | Busy % per *physical* P-core | Run-queue depth > physical cores, E-core / SMT thread contention | Thermal throttling, clock drops | Set threads = `physical P-cores - 1..2` (never logical HT count); pin NUMA on Linux |
| **Storage (NVMe / SSD / eMMC)** | Sequential read MB/s during model cold load | I/O wait stalls, antivirus on-access scan locks on multi-GB blobs | Slow model swaps (> 30s) | Store models on fastest NVMe/SSD, use zero-copy hard-links/clones, exclude blob reads from scripts |

---

## 3. Amdahl's Law, Gustafson's Law & Universal Scalability Law (USL)

- **Amdahl's Law (Fixed-Problem Speedup):** $\text{Speedup} = \frac{1}{(1 - P) + P/S}$ — autoregressive decode is strictly sequential without speculative decoding, and unbudgeted CPU-GPU layer splits add PCIe synchronization tax every token.
- **Gustafson's Law (Scaled Parallelism):** Increasing prompt batch size or concurrent requests scales useful parallel compute (prefill GEMMs and continuous batching) when hardware has headroom.
- **Universal Scalability Law (Neil Gunther — USL):**

$$C(N) = \frac{N}{1 + \alpha(N - 1) + \beta N(N - 1)}$$

Where $\alpha$ is **serialization/contention** (lock waits, memory-bus saturation) and $\beta$ is **coherency delay** (cache-line bouncing across CPU E-cores/NUMA nodes, or PCIe all-reduce sync across multi-GPU Tensor Parallelism). Unlike Amdahl's asymptotic plateau, $\beta > 0$ causes **retrograde throughput**—adding more CPU threads beyond physical P-cores or spreading small models across multiple PCIe GPUs actively makes tok/s *slower*.

- **Offload Rule of Thumb:**
  - **Full fit ($\text{Model} + \text{KV} + \text{Overhead} \le \text{Free VRAM}$):** Always offload **100%** (`offloadRatio = 1.0` / `-ngl 999`).
  - **Intentional hybrid split:** Cap GPU layers strictly below physically free VRAM. Even **1 layer overflowing** dedicated VRAM into WDDM Shared RAM is slower than intentionally keeping 2–4 extra layers in native CPU RAM (or offloading MoE routed experts via `--n-cpu-moe` / `-ot "exps=CPU"`).

---

## 4. Little's Law ($L = \lambda W$) & Concurrency Budgeting

$$L = \lambda \times W$$

Where $L$ = concurrent active requests (`OLLAMA_NUM_PARALLEL` / `numParallelSessions`), $\lambda$ = completion throughput, and $W$ = end-to-end latency ($\text{TTFT} + N_{\text{out}} \times \text{TPOT}$).

- Every parallel slot allocates a **full independent KV cache** ($L \times \text{KV}_{\text{ctx}}$). Setting `num_parallel=4` on a consumer GPU quadruples KV memory and steals VRAM from model weights.
- **Desktop / Single-User Rule:** Always set `OLLAMA_NUM_PARALLEL=1`, `OLLAMA_MAX_LOADED_MODELS=1`, and LM Studio `numParallelSessions: 1` unless explicitly serving a multi-user LAN server with ample VRAM (e.g., ≥ 24 GB running vLLM continuous batching).

---

## 5. KV Cache & Architecture Memory Equations

### Exact KV Cache Footprint

$$\text{KV Bytes per Token} = 2 \times n_{\text{layers}} \times n_{\text{kv\_heads}} \times d_{\text{head}} \times \text{Bytes per Element}$$

$$\text{Total KV VRAM} = \text{KV Bytes per Token} \times S_{\text{context}} \times B_{\text{parallel}}$$

- **`Bytes per Element`:** `2` for `f16`/`bf16`, `1` for `q8_0`/`fp8` (**50% savings**), `0.5` for `q4_0` (**75% savings**).
- **Compute / Scratch Buffer Margin:** Always reserve **350–700 MiB** (up to ~1 GiB at high batch/vision projector sizes) on top of `Weights + KV Cache` for activation tensors, vision `mmproj` encoders, and runtime scratchpads.

### Architecture Modifiers

| Architecture Family | Examples | Memory & Speed Behavior | Optimization Implication |
| :--- | :--- | :--- | :--- |
| **MHA (Multi-Head Attention)** | Legacy models (Llama 2, older GPT) | $n_{\text{kv\_heads}} = n_{\text{query\_heads}}$ (huge KV growth) | Aggressive KV quant (`q8_0`/`q4_0`) & tight context caps mandatory |
| **GQA (Grouped-Query Attention)** | Llama 3.x, Gemma 2/3/4, Qwen 2.5/3 | Shares KV heads across query groups (4×–8× smaller KV) | Enables 16K–64K context cleanly with FlashAttention + `q8_0` KV |
| **MLA (Multi-Head Latent Attention)** | DeepSeek-V2 / V3 / R1 | Compresses KV into a low-rank latent vector | Ultra-lean long-context KV footprint; prioritize weight VRAM fit |
| **Hybrid SSM / Linear Attention** | Qwen 3.5 / 3.8 (DeltaNet/Gated), Mamba-Hybrid, Jamba | Recurrent state is **constant-size** ($O(1)$) for SSM layers; only periodic full-attention layers grow KV | Much lower long-context KV cost than pure transformers; still verify full-attention layer KV + compute buffer |
| **MoE (Mixture of Experts)** | Mixtral, Qwen-MoE, DeepSeek-V3/R1 | **VRAM capacity** = *total* parameters; **decode speed** = *active* parameters per token | Even with CPU/hybrid offload of inactive experts, active compute stays fast if active weights + router fit hot memory |

---

## 6. Quantization, Attention, Sampling & Acceleration Algorithms

### Weight Quantization Algorithms & Decision Ladder

| Algorithm / Format | Core Mechanism | Approx. Size | Best Use Case |
| :--- | :--- | :---: | :--- |
| **`Q8_0`** | Uniform 8-bit block quantization | ~1.05 B/param | Virtually lossless; small models (≤ 4B) with ample VRAM |
| **`Q6_K` / `Q5_K_M`** | GGUF mixed-precision K-quants | ~0.70–0.82 B/param | Near-FP16 fidelity when VRAM comfortably fits target context |
| **`Q4_K_M` / MLX 4-bit** | Group-wise K-quant / native MLX 4-bit | ~0.58–0.62 B/param | **Universal default** for consumer GPUs, Apple Silicon, Chromebooks |
| **`IQ4_XS` / `IQ4_NL` / Unsloth Dynamic** | Importance-matrix (`imatrix`) or layer-adaptive dynamic precision | ~0.45–0.55 B/param | Best quality when `Q4_K_M` barely misses 100% VRAM/RAM fit (including massive MoEs) |
| **AWQ / GPTQ / SmoothQuant** | Activation-aware salient-weight protection (AWQ), Hessian 2nd-order error compensation (GPTQ), outlier migration to INT8 (SmoothQuant) | 4-bit / 8-bit | High-throughput **vLLM / SGLang** CUDA serving |
| **QTIP / EXL3 (ExLlamaV3)** | Hadamard incoherence rotation + Trellis Coded Quantization (TCQ) | Fractional (e.g., `2.5–4.25 bpw`) | Squeezing maximum quality into exact NVIDIA VRAM budgets (`tabbyAPI`) |

### Core Inference, Context & Sampling Algorithms

1. **FlashAttention-2/3 (`-fa on` / `OLLAMA_FLASH_ATTENTION=1`):** Keeps tiled attention intermediates inside fast on-chip SRAM with online softmax instead of writing $O(N^2)$ matrices to VRAM. Cuts long-context memory, accelerates prefill, and unlocks KV quantization (`q8_0` default 50% savings; `q4_0` 75% extreme fallback).
2. **PagedAttention (vLLM) & RadixAttention (SGLang):** **PagedAttention** stores KV cache in fixed-size virtual pages to eliminate memory fragmentation under multi-user batching. **RadixAttention** organizes cached KV prefixes in a radix tree so shared system prompts, tool schemas, and few-shot trees reuse prefill automatically across requests.
3. **Chunked Prefill, `n_batch` vs. `n_ubatch` & Prompt Caching:** Splitting huge prompts into bounded chunks (`n_batch` logical, `n_ubatch` physical hardware pass—drop `-ub 256` on ≤ 6 GB GPUs) prevents prefill OOM spikes and TTFT starvation. Prompt caching (`--cache-reuse`, `--enable-prefix-caching`) eliminates redundant prefill in agent loops (OpenAI Codex, Grok Build, Claude Code, Antigravity, Hermes, n8n).
4. **Speculative Decoding (Draft Model & EAGLE):** Pairs a fast draft model (`-md <draft.gguf>`) or feature-level **EAGLE** head with target-model parallel verification for **1.5×–2.5× decode speedup** when memory-bandwidth bound (only if both fit 100% in fast VRAM/UMA).
5. **RoPE & YaRN Context Scaling:** **YaRN** (Yet another RoPE extensioN) dynamically scales position-embedding frequencies per dimension to extend native context cleanly without catastrophic perplexity collapse.
6. **Modern Sampling & Grammar Algorithms (`Min-P`, `DRY`, `XTC`, `GBNF`):**
   - **Min-P:** Dynamically prunes tokens below $p_{\min} \times P_{\max}$, outperforming rigid Top-P across temperatures.
   - **DRY (Don't Repeat Yourself):** Context-aware n-gram anti-loop penalty that prevents long-output degeneration without corrupting JSON/code like legacy `repeat_penalty`.
   - **XTC:** Clips top-probability cliches for creative diversity (**disable** for coding, math, and JSON).
   - **GBNF:** Enforces context-free JSON/tool grammars directly at token sampling (separate `<think>` blocks first on reasoning models; see [model-families-and-tuning.md](#las-model-families-and-tuning)).

---

## 7. Closed-Loop A/B Benchmarking Protocol

Never claim an optimization worked without before-and-after measurements:

1. **Isolate the Engine:** Unload all competing inference engines (`POST /api/generate` with `keep_alive: 0` for Ollama; `lms unload --all` for LM Studio). Verify zero residual VRAM allocation.
2. **Check Pre-Run Headroom:** Record physically free dedicated VRAM (or macOS free/wired UMA; Linux VRAM; ChromeOS uncompressed RAM + `zram` used).
3. **Run Controlled Micro-Benchmarks:**
   - **`llama.cpp`:** `llama-bench -m <model.gguf> -p 512 -n 128 -ngl <N> -fa 1 -ctk q8_0 -ctv q8_0 -t <threads> -r 3` → record median **PP512** (prefill tok/s) and **TG128** (decode tok/s).
   - **LM Studio:** `lms load <indexed-path> --exact --estimate-only` (use `--exact` so CLI runs never stall on interactive disambiguation prompts) to verify GPU VRAM estimate stays safely below physically free VRAM before loading.
   - **Ollama HTTP API:** Send a deterministic prompt (`temperature: 0`, `num_predict: 128`) to `POST http://127.0.0.1:11434/api/generate` and compute:
     - $\text{PP tok/s} = \text{prompt\_eval\_count} / (\text{prompt\_eval\_duration} \times 10^{-9})$
     - $\text{TG tok/s} = \text{eval\_count} / (\text{eval\_duration} \times 10^{-9})$
   - **Apple MLX:** `mlx_lm.generate --model <repo> --prompt "..." --max-tokens 128` → captures prompt tok/s, generation tok/s, and peak GB directly.
4. **Verify Stability Under Load:** Run 1 warm-up pass + 3 measured passes to catch laptop/GPU thermal throttling, and verify **Shared GPU Memory / swap / `zram`** did not climb during decode.
5. **Report Before vs. After Delta:** Always present a concise comparison table: Free VRAM/UMA, PP (tok/s), TG (tok/s), TTFT, and Paging/Swap status.


<a id="las-model-families-and-tuning"></a>

# Open-Weight Model Families — Architectures, Sampling & Community Tuning

Official model-card defaults and `r/LocalLLaMA` / `llama.cpp` engineering playbooks for tuning major open-weight LLM families locally. Always combine these model-specific settings with hardware memory budgets from [inference-methodology.md](#las-inference-methodology).

---

## 1. Quick Model-Family Tuning Matrix

| Model Family | Attention / Memory Architecture | Official / Recommended Sampling Baseline | Key Local Tuning Rule |
| :--- | :--- | :--- | :--- |
| **Qwen 3 / 3.5 / 3.8** | Dense, MoE, & Hybrid Gated DeltaNet/SSM; 256K native context | **Thinking:** `temp=0.6`, `top_p=0.95`, `top_k=20`, `min_p=0` <br> **Non-thinking:** `temp=0.7`, `top_p=0.8`, `top_k=20` | Never use greedy `temp=0` in thinking mode (causes `<think>` repetition loops); reserve 300–700 MiB for vision `mmproj` |
| **Gemma 3 / Gemma 4** | Alternating local sliding-window + global attention; Gemma 4 Per-Layer Embeddings & MoE (`26B-A4B`) | `temp=1.0`, `top_p=0.95`, `top_k=64` (`min_p=0.01` optional) | Sliding-window layers dramatically reduce long-context KV cost; keep high `top_k=64` per Google official config |
| **Llama 3.x / Llama 4** | GQA (Llama 3.x) & sparse MoE + ultra-long context (Llama 4 Scout / Maverick) | `temp=0.6–0.7`, `top_p=0.9`, `min_p=0.05` | For MoE variants exceeding VRAM, keep attention on GPU and offload routed experts via `--n-cpu-moe` / `-ot "exps=CPU"` |
| **DeepSeek-V3 / R1 & Distills** | **MLA** (low-rank latent KV cache) + large sparse MoE | `temp=0.6` (`0.5–0.7`), `top_p=0.95`, `rep_penalty=1.0–1.05` | MLA keeps long-context KV tiny; put instructions in user prompt on base R1; prefer Unsloth Dynamic Quants or `IQ4_XS` |
| **Mistral / Mixtral / Devstral** | GQA + Sliding-Window Attention (SWA) & sparse MoE | `temp=0.2–0.7` (lower for code/Devstral), `min_p=0.05` | Strict chat-template / tool-call formatting; strong dense coding performance on 6–12 GB GPUs |
| **Phi-4 / Compact Reasoning** | Compact dense GQA (3.8B–14B) | `temp=0.6–0.8`, `top_p=0.95`, `min_p=0.05` | High reasoning density per GB; fits 100% in 6–12 GB VRAM at `Q4_K_M`/`Q5_K_M` with fast decode |

---

## 2. Detailed Family Playbooks

### Qwen 3 / Qwen 3.5 / Qwen 3.8 (Dense, MoE & Hybrid DeltaNet)
- **Architecture & KV Behavior:**
  - Newer Qwen 3.5/3.8 architectures combine full-attention layers with **Gated DeltaNet / linear-attention hybrid layers** whose recurrent state is constant-size ($O(1)$), drastically lowering long-context KV memory growth compared to pure GQA transformers.
  - Native context often advertises **262,144 tokens (256K)**—always cap client `num_ctx` / `contextLength` (e.g., `8192`–`32768` or `65536` for agent floors) so clients don't allocate a multi-GB 256K KV cache by default.
- **Thinking Mode & Sampling Gotchas:**
  - In thinking mode (`<think>...</think>`), follow Qwen's official baseline: `temperature=0.6`, `top_p=0.95`, `top_k=20`, `presence_penalty=0.0..1.5` (light presence penalty helps if loops occur). **Avoid `temperature=0` (greedy decoding) during thinking**—it reliably triggers endless self-correction loops.
  - Disable thinking mode (`/no_think` or server `--reasoning off` / `enable_thinking: false`) for latency-sensitive chat, autocomplete, or strict JSON extraction nodes (e.g., n8n routers).
- **Multimodal (`mmproj`):** Budget an extra 350–750 MiB VRAM when loading a vision projector alongside weights.

### Gemma 3 / Gemma 4 (Google)
- **Architecture & KV Behavior:**
  - Uses **alternating local sliding-window and global attention layers** (e.g., 5:1 local-to-global ratio), keeping KV cache growth far leaner than pure full-attention models at 16K–128K context.
  - **Gemma 4** adds **Per-Layer Embeddings** / native multimodal integration on edge tiers and sparse MoE tiers (e.g., `26B-A4B`, where only ~4B parameters activate per token—yielding 4B-class decode speed once total weights fit fast memory).
- **Sampling & Quantization:**
  - Follow Google's official upstream defaults: `temperature=1.0`, `top_p=0.95`, `top_k=64` (lowering temperature mildly to `0.6–0.8` is fine for deterministic code/JSON, but keep `top_k=64`—restricting `top_k` too tightly hurts Gemma quality).
  - Gemma models are sensitive to extreme low-bit quantization; prefer **`Q4_K_M`**, **`Q5_K_M`**, or **`IQ4_XS`** (avoid `Q2_K`/`Q3_K_S` unless strictly memory-bound).

### Llama 3.x / Llama 4 (Scout & Maverick MoE)
- **Architecture & Memory:**
  - Llama 3.x uses GQA (8 KV heads) with standard RoPE/YaRN context scaling.
  - **Llama 4** introduces sparse MoE architectures with huge native context capacities. Total parameter count governs RAM/VRAM capacity, while active parameters govern tokens/sec.
- **Community MoE Offloading (`llama.cpp`):**
  - When a Llama 4, Qwen-MoE, or Gemma 4 MoE model exceeds discrete VRAM, **never blindly split sequential layers** (`-ngl`). Instead, pin attention, embeddings, and KV cache to VRAM and offload only the bulky routed FFN expert tensors to system RAM:
    ```bash
    # Modern llama.cpp MoE flags (keep attention/KV on GPU; spill routed experts to CPU RAM)
    llama-server -m <moe-model.gguf> -ngl 999 --n-cpu-moe <N> -fa on -ctk q8_0 -ctv q8_0
    # Legacy/explicit regex tensor override equivalent:
    llama-server -m <moe-model.gguf> -ngl 999 -ot "\.ffn_.*_exps\.=CPU" -fa on
    # Optional dynamic hot-expert VRAM cache when supported:
    # --moe-cache-mib <MiB>
    ```
  - Pair with NUMA binding (`numactl`) and Transparent Huge Pages (`madvise`) on Linux or high-bandwidth dual/quad-channel DDR5 for maximum CPU-expert throughput.

### DeepSeek-V3 / DeepSeek-R1 & Distills
- **Architecture:** **Multi-Head Latent Attention (MLA)** compresses K/V projections into a compact low-rank latent vector before caching—slashing KV VRAM dramatically at 32K–128K context.
- **Official & `r/LocalLLaMA` Tuning Rules:**
  - Set `temperature=0.6` (`0.5–0.7`) and `top_p=0.95`. Keep `repeat_penalty` disabled (`1.0`) or very light (`<= 1.05`)—strong repetition penalties break math notation, code syntax, and `<think>` tags.
  - On base DeepSeek-R1 models, avoid putting complex instructions in a separate `system` prompt; embed formatting instructions directly inside the `user` prompt (per DeepSeek's official usage card).
  - For massive MoE builds on consumer RAM+VRAM rigs, community **Unsloth Dynamic Quants** (which preserve critical routing/attention layers at higher precision while compressing bulk experts down to 1.58–4 bits) or **`ik_llama.cpp`** IQ/KS quants yield significantly lower perplexity per gigabyte than uniform quants.

### Mistral / Mixtral / Devstral & Phi-4
- **Mistral / Devstral:** Strong tool-calling and coding precision in 7B–24B dense tiers; lower temperature (`0.15–0.4`) for deterministic coding/FIM and use `min_p=0.05` instead of aggressive `top_p` truncation.
- **Phi-4 (3.8B–14B):** High reasoning-per-parameter density; fits 100% inside 6–12 GB consumer GPUs at `Q4_K_M`–`Q6_K`, making it ideal for fast local agents and edge/Chromebook deployments.

---

## 3. Reasoning Models, Sampling Hygiene & GBNF Structured Output Guardrails

1. **Modern Sampling Order (`r/LocalLLaMA` Consensus):**
   - Prefer **Min-P** (`0.02`–`0.08`) over narrow Top-P (`0.8`–`0.9`) for coherent creative/technical output without clipping valid low-probability tokens.
   - Replace legacy `repeat_penalty` (`1.1+`, which corrupts JSON keys, indentation, and math) with **DRY** (`dry_multiplier=0.8`, `dry_base=1.75`, `dry_allowed_length=2`) when preventing long-context phrase loops.
   - Keep **XTC** disabled (`0.0`) for coding, math, tool calling, and structured JSON (use XTC strictly for creative prose diversity).
2. **GBNF / JSON Schema + Reasoning (`<think>`) Conflict:**
   - Applying a strict JSON **GBNF** grammar across the *entire* output stream of a reasoning model (`Qwen 3/3.5`, `DeepSeek-R1`, `Gemma 4` thinking) fails because `<think>` is not valid JSON.
   - **Correct Pattern (for `llama.cpp`, Ollama, LM Studio, and n8n AI Agents):**
     - Either use an engine with native reasoning-field separation (`--reasoning-format deepseek` / `reasoning_content` parsing) that applies JSON grammar *only* after `</think>`,
     - Or explicitly disable thinking mode (`/no_think` / `--reasoning off`) on structured-JSON extraction, classification, and tool-routing steps.
3. **Verify Exact Chat Templates:**
   - Mismatched Jinja chat templates silently degrade tool-calling accuracy and cause infinite generation (missing EOS/stop token). Always inspect GGUF metadata or official Hugging Face `tokenizer_config.json` when onboarding a newly released model architecture.

---

## 4. Model Lifecycle, Supersession Detection & Automatic Cross-Tool Redirection

Always run this audit whenever inspecting a device's local AI stack, onboarding newly downloaded models, or reclaiming disk space.

### A. Multi-Store Safe Inventory Scan
Inspect every local model registry without stream-reading multi-GB blobs on AV-monitored drives:
- **Ollama:** `GET http://127.0.0.1:11434/api/tags` and JSON manifests under the Ollama models root (`manifests/`).
- **LM Studio / Bionic:** `lms ls --json` and per-model preset directories (`user-concrete-model-default-config/`).
- **Other Stores:** Hugging Face cache (`~/.cache/huggingface/hub/`), `llama.cpp` / MLX / Jan model folders, and `vLLM`/`SGLang` local caches.

### B. Supersession Classification Rules (With False-Positive Guardrails)
Group installed models by **Family Lineage**, **Parameter / VRAM Tier**, **Role / Capability**, and **Quantization**:

- **Flag as Superseded / Redundant:**
  1. **Direct Lineage Upgrade (Same Family + Same Tier + Same Role):** e.g., `qwen2.5:7b` superseded by `qwen3:8b`, `qwen3.5:4b` superseded by `qwen3.8:4b`, `gemma2:9b` / `gemma3:12b` superseded by `gemma4:12b`, `llama3.1:8b` superseded by `llama3.3` / `llama4`, or an older dated snapshot superseded by a newer digest/revision of the same model.
  2. **Same-Model Quantization or Copy Redundancy:** Multiple quantizations of the identical model version (e.g., `Q4_K_M` + `Q8_0`) where one clearly fits the target VRAM tier better, or **unlinked duplicate GGUF copies** sitting in both Ollama and LM Studio instead of zero-copy hard-links/APFS clones.
- **Never Falsely Flag as Superseded (Strict Guardrails):**
  1. **Distinct VRAM / Speed Tiers:** A fast daily-driver **4B** model is *not* superseded by a heavier **12B** or **27B** model—they serve different latency and multitasking budgets.
  2. **Distinct Roles or Variants:** Standard aligned vs. uncensored/abliterated/heretic variants, vision-capable (`mmproj`) vs. text-only, dedicated coding models (e.g., `Devstral`, `Qwen-Coder`) vs. general chat, or embedding models (`nomic-embed-text`, `EmbeddingGemma`) vs. chat LLMs.

### C. Cross-Tool Dependency Audit & Mandatory User Confirmation Gate
Before asking the user to delete any flagged model, check which active tools still reference it (`Hermes`, `Perplexity`, `Bionic`, `LM Studio`, `n8n` workflows, `Open WebUI`, `AnythingLLM`, and local mode switchers). Present a concise **Supersession Report Table**:

| Older Model (Flagged) | Newer Superseding Model | Reason | Active Tools to Redirect | True Reclaimable Disk Space |
| :--- | :--- | :--- | :--- | :---: |
| `<old_model>` | `<new_model>` | Newer release in same lineage & tier | `<tools_list>` (or `None`) | `<X.X GB>` (noting hard-link/clone sharing) |

- **NEVER auto-delete any model.** Wait for explicit user approval (remove all flagged, remove selected models, or keep all).
- **Hard-Link / Clone Disk-Space Rule:** When a model is hard-linked (NTFS/POSIX) or cloned (APFS) between Ollama and LM Studio/Bionic, deleting from only one store frees **0 bytes** until removed from *all* linked paths.

### D. Mandatory Automatic Cross-Tool Redirection & Atomic Cleanup (After Approval)
When the user approves removing a superseded older model, execute these steps in exact order so existing workflows keep working uninterrupted:

1. **Unload from Memory:** Unload the old model if active (`POST /api/generate` with `keep_alive: 0` for Ollama; `lms unload --all` for LM Studio).
2. **Ensure the Superseding Model Is Onboarded Everywhere:** Confirm the retained latest model already has its zero-copy link, tier-matched concrete default presets (LM Studio + Bionic), and endpoint registration before deleting the old one.
3. **Automatically Redirect Every Active Tool Referencing the Removed Model:**
   - **Hermes (`config.yaml`):** If `model.default` references the old model, update `model.default` to the superseding model tag; replace the old tag in `providers.*.models` with the superseding tag. **Preserve** user overrides (`context_length: 65536`, `ollama_num_ctx: 65536`, `reasoning_effort`, `approvals.mode`) and validate via `hermes_cli.config.load_config()`.
   - **Perplexity Desktop (`user-settings.json`):** Stop `Perplexity` + `perplexity-rpc-server`, update `values.inference_model` to the superseding model ID matching `inference_base_url` (LM Studio slug vs. Ollama tag) and sync `values.inference_vision_enabled` (`true`/`false`), write UTF-8 without BOM, then relaunch cleanly.
   - **Bionic (`external-api-models.json` & concrete presets):** Stop `Bionic`, replace the old external Ollama entry with the superseding model (matching `vision` and `maxContextLength`), ensure the new concrete preset exists, then relaunch cleanly.
   - **n8n (Self-Hosted Workflows):** Back up workflows/database first (`pg_dump` or workflow JSON export). Query `workflow_entity` (PostgreSQL/SQLite) or the n8n REST API for any Ollama Chat/Embeddings, OpenAI Chat Model, or AI Agent node referencing the old model name; redirect each node's model parameter to the superseding model's exact ID for that credential's backend (Ollama tag vs. LM Studio/OpenAI-compatible slug) and verify `/healthz` + valid workflow JSON.
   - **Open WebUI & AnythingLLM:** Update default model env/DB pointers (`DEFAULT_MODELS`, workspace `chatModel` settings) to the superseding model so saved chats and RAG workspaces keep running cleanly.
   - **Mode Switchers / Helper Scripts:** Replace the removed model entry in any local offload switcher (e.g., `ai-mode` model table) with the superseding model and its tier-appropriate offload ratios.
4. **Atomic Multi-Store Removal:**
   - Delete from Ollama (`DELETE http://127.0.0.1:11434/api/delete` or `ollama rm <tag>` when Ollama is running).
   - Remove the hard-linked/cloned LM Studio folder (`<lmstudio_models>/ollama/<old-slug>/`) and old concrete preset JSONs from both LM Studio and Bionic.
   - Clean any orphaned GGUF/HF cache directories for the removed model.
5. **Post-Cleanup Verification:**
   - Verify actual disk space reclaimed (`free GB before → after`).
   - Validate syntax & UTF-8 no-BOM on every edited JSON/YAML/DB record.
   - Confirm **zero dangling references** to the removed model remain across all tools, send a quick smoke test to the redirected superseding model, and refresh any local inventory sync snapshot.

### E. Automated Upstream Model Update & Self-Healing Removal Sync
When configuring a recurring schedule (e.g., Antigravity Scheduled Automation, cron, or Task Scheduler) to keep local models fresh and self-healing:

1. **Zero-Waste Same-Tag Digest Audit:** Compare each installed Ollama model's local manifest layer digests (`application/vnd.ollama.image.model` + `projector`) against upstream `GET https://registry.ollama.ai/v2/<ns>/<repo>/manifests/<tag>` (`Accept: application/vnd.docker.distribution.manifest.v2+json`). This works even when the Ollama daemon is stopped and avoids redundant pulls.
2. **Unattended Auto-Pull Safety Gates:**
   - **Never interrupt active inference:** Query `GET /api/ps` (Ollama) and `lms ps` (LM Studio); skip any model currently loaded in VRAM.
   - **Disk-space gate:** Require free space `>= 1.5×` model size before calling `POST /api/pull`.
   - **Atomic zero-copy refresh:** After pulling an updated digest, atomically replace hard-links/APFS clones into LM Studio/Bionic (deleting the stale link first so old blobs can be reclaimed) while keeping tier-matched concrete presets intact.
3. **Approval-Gated Major/Minor Upgrades:** Check upstream release lists for brand-new major/minor versions in the same lineage & VRAM tier (e.g., `qwen3.8:4b`, `gemma5:12b`) and **flag them for user approval**—never auto-pull unrequested major version jumps.
4. **Self-Healing Locally-Removed Model Reconciliation:**
   - On every run, detect models removed locally (still referenced in LM Studio hard-link folders/presets, Bionic `external-api-models.json`, Hermes `config.yaml`, Perplexity `user-settings.json`, `n8n` workflows, Open WebUI, AnythingLLM, or mode switchers, yet absent from Ollama manifests).
   - Select the best remaining installed fallback model (**same VRAM tier + role → same VRAM tier → newest installed model**), back up configs (`.bak`), automatically redirect every referencing tool (preserving user overrides like `reasoning_effort` and context floors), delete dangling hard-link folders & orphan presets, and refresh the live inventory snapshot.




<a id="las-n8n-local-ai"></a>

# n8n Self-Hosted Local AI Setup, Configuration & Optimization

Cross-platform runbook for installing, securing, connecting, and hardware-tuning self-hosted **n8n** workflows against local inference engines (**Ollama, LM Studio, `llama.cpp`, Apple MLX, vLLM, SGLang**) across **Windows, macOS, Linux, and ChromeOS**.

---

## 1. Deployment Modes by Host Hardware

Choose the deployment architecture based on available RAM, OS, and expected concurrency:

| Deployment Mode | Best For | Memory Overhead | Critical Networking / DB Rules |
| :--- | :--- | :---: | :--- |
| **Docker Compose — Regular Mode** | Single-user workstations (16+ GB RAM) on Windows/macOS/Linux | ~500 MB–1.5 GB (+ Docker VM on Win/macOS) | Add `extra_hosts: ["host.docker.internal:host-gateway"]`; SQLite (`DB_SQLITE_POOL_SIZE`) or PostgreSQL |
| **Docker Compose — Self-Hosted AI Starter Kit** | Full local RAG stack (`n8n` + `PostgreSQL` + `Qdrant` + `Ollama`) | ~1.5–3 GB + LLM VRAM/RAM | Pin PostgreSQL & Qdrant memory limits so RAG containers never starve LLM weights |
| **Docker Compose — Queue Mode (`EXECUTIONS_MODE=queue`)** | High-throughput LAN / multi-user servers (≥ 24 GB VRAM running vLLM/SGLang) | Main + Redis + Workers + PostgreSQL | **NEVER use SQLite with Queue Mode** — PostgreSQL is mandatory to prevent DB locks/corruption |
| **Native Node.js (`npm` / `npx n8n`)** | Low-RAM laptops (8–16 GB) & **ChromeOS Crostini** | ~300–600 MB (zero Docker VM overhead) | Connects directly to `http://127.0.0.1:<port>` with zero container bridge latency |

### Docker Compose Template (Bridged to Host Local AI Engines)

When n8n runs inside Docker, `localhost` resolves to the container itself—never the host. Map `host.docker.internal` explicitly so n8n reaches host-side Ollama (`11434`), LM Studio (`1234`), `llama-server` (`8080`), or `mlx_lm.server`:

```yaml
services:
  n8n:
    image: n8nio/n8n:latest
    restart: unless-stopped
    ports:
      - "127.0.0.1:5678:5678"
    extra_hosts:
      - "host.docker.internal:host-gateway"
    environment:
      - GENERIC_TIMEZONE=UTC
      - N8N_ENCRYPTION_KEY=${N8N_ENCRYPTION_KEY}
      - N8N_DEFAULT_BINARY_DATA_MODE=filesystem
      - N8N_RUNNERS_ENABLED=true
      - N8N_CONCURRENCY_PRODUCTION_LIMIT=1
      - EXECUTIONS_DATA_PRUNE=true
      - EXECUTIONS_DATA_MAX_AGE=168
      - EXECUTIONS_DATA_SAVE_ON_SUCCESS=none
      - EXECUTIONS_DATA_SAVE_ON_ERROR=all
      - NODE_OPTIONS=--max-old-space-size=2048
      # SQLite single-instance tuning (replace with DB_TYPE=postgresdb for Queue Mode)
      - DB_SQLITE_POOL_SIZE=4
    volumes:
      - n8n_data:/home/node/.n8n

volumes:
  n8n_data:
```

### Native Node.js Setup (Low-RAM Hosts & ChromeOS Crostini)

Use native Node.js LTS when Docker Desktop's VM overhead (2–4 GB RAM on Windows/macOS) or Crostini's `zram` budget would force LLM eviction:

```bash
# Install globally (or run ephemeral via npx n8n)
npm install -g n8n
export N8N_USER_FOLDER="$HOME/.n8n"
export N8N_ENCRYPTION_KEY="<generate-32-byte-random-hex>"
export N8N_DEFAULT_BINARY_DATA_MODE=filesystem
export N8N_CONCURRENCY_PRODUCTION_LIMIT=1
export EXECUTIONS_DATA_PRUNE=true
export EXECUTIONS_DATA_MAX_AGE=168
export EXECUTIONS_DATA_SAVE_ON_SUCCESS=none
export NODE_OPTIONS="--max-old-space-size=1536"
n8n start
```

---

## 2. Core Configuration, Database & Security Hygiene

1. **Persist `N8N_ENCRYPTION_KEY`:** Always set and back up a dedicated random key before creating credentials. Losing it renders encrypted credentials inside `database.sqlite` / PostgreSQL unreadable on migration.
2. **Database Selection Rule:**
   - **Single-user / personal desktop:** SQLite with `DB_SQLITE_POOL_SIZE=2..4` is lightweight and simple.
   - **Concurrent webhooks / Queue Mode (`EXECUTIONS_MODE=queue`) / heavy RAG:** Switch to **PostgreSQL** (`DB_TYPE=postgresdb`) + **Redis** (`QUEUE_BULL_REDIS_HOST`). Never run SQLite under Queue Mode.
3. **Task Runners (`N8N_RUNNERS_ENABLED=true`):** Isolates JavaScript/Python **Code nodes** inside subprocess task runners so heavy JSON transforms or scripts cannot freeze the main n8n event loop or leak heap memory into webhook listeners.
4. **Host-Side Local AI Listener Binding (Docker Only):**
   - If Dockerized n8n cannot reach `http://host.docker.internal:11434` (Ollama) or `:1234/v1` (LM Studio), the host inference server is bound strictly to `127.0.0.1`.
   - Bind safely to the Docker bridge or local LAN interface (`OLLAMA_HOST=0.0.0.0:11434` with OS firewall restricting port `11434` to localhost + Docker subnet; or enable "Serve on Local Network" in LM Studio) rather than exposing unauthenticated AI ports to public networks.

---

## 3. Hardware-Matched Local AI Optimization

Apply [inference-methodology.md](#las-inference-methodology) directly to n8n workflow orchestration:

### A. Concurrency ↔ VRAM Alignment (Little's Law & USL)
- Every simultaneous n8n AI workflow invocation demands an active inference slot on the local LLM server.
- **Consumer Single-GPU / Unified Memory Rule (6–16 GB VRAM or ≤ 32 GB UMA):**
  - Match `N8N_CONCURRENCY_PRODUCTION_LIMIT=1` (or `2` max if `OLLAMA_NUM_PARALLEL=2` fits comfortably in VRAM). Excess incoming webhooks queue cleanly in FIFO order instead of triggering simultaneous KV-cache allocation, WDDM Shared-RAM eviction, or OOM crashes.
- **High-VRAM Server Rule (≥ 24 GB CUDA/ROCm running vLLM or SGLang):**
  - Enable `EXECUTIONS_MODE=queue` with Redis + worker `--concurrency=<N>` matched to vLLM/SGLang continuous-batching slots, respecting the **Universal Scalability Law** knee where TPOT latency begins climbing steeply.

### B. Memory, Execution History & Binary Payload Hygiene
LLM agent workflows generate megabytes of JSON tool-call traces, retrieved RAG chunks, and PDFs:
- **`EXECUTIONS_DATA_PRUNE=true` + `EXECUTIONS_DATA_MAX_AGE=168` (7 days) or `336` (14 days):** Prevents runaway SQLite/PostgreSQL growth.
- **`EXECUTIONS_DATA_SAVE_ON_SUCCESS=none` + `EXECUTIONS_DATA_SAVE_ON_ERROR=all`:** Eliminates massive DB write I/O and RAM spikes from successful high-frequency AI workflows while retaining full debugging traces on failures.
- **`N8N_DEFAULT_BINARY_DATA_MODE=filesystem`:** Keeps PDFs, audio, and vision images on disk instead of inside DB rows or Node.js heap.
- **`NODE_OPTIONS=--max-old-space-size=<MB>`:** Size deliberately so `OS + n8n Heap + Local LLM RAM/KV` stays below uncompressed physical RAM (e.g., `1536`–`2048` MB on 16–24 GB hosts; `4096` MB on 32+ GB hosts).

### C. Local LLM, Embeddings & Vector Store Node Tuning
1. **Endpoint Mapping:**
   - **Ollama Chat / Embeddings Node:** `http://host.docker.internal:11434` (Docker) or `http://127.0.0.1:11434` (native).
   - **OpenAI Chat Model / Custom Base URL:** Point to LM Studio (`http://host.docker.internal:1234/v1`), `llama-server` (`:8080/v1`), `mlx_lm.server`, vLLM, or SGLang (any placeholder API key like `local` when auth is disabled).
2. **Timeouts & Cold-Load Alignment:**
   - Local models—especially hybrid CPU/GPU 12B–27B models or CPU-only Crostini builds—take 10–60 s on cold load plus long prefill/decode turns.
   - Increase n8n HTTP Request / AI Agent node timeouts (`120000`–`300000` ms) and set `OLLAMA_KEEP_ALIVE=5m` (or LM Studio `jitModelTTL=300s`) so chained agent steps do not unload and cold-reload weights mid-workflow.
3. **Coordinating Embeddings + Chat Models on Small GPUs (≤ 8 GB VRAM):**
   - Loading a chat LLM and a separate embedding model simultaneously in VRAM can trigger silent WDDM paging or OOM.
   - Use ultra-compact embeddings (`nomic-embed-text` ~85 MB, `all-minilm` ~46 MB) or run the embedding model on CPU while keeping the chat model 100% on GPU. When using **Qdrant** or **pgvector** for RAG, cap chunk sizes (`512`–`1024` tokens) and batch sizes (`16`–`32`) to avoid embedding OOM spikes.
4. **Structured Outputs, Tool Calling & Reasoning Models:**
   - Pair n8n's **Structured Output Parser** with local server JSON mode / **GBNF** grammars for deterministic downstream node inputs.
   - **Reasoning Model Caveat (Qwen 3/3.5, DeepSeek-R1, Gemma 4):** As documented in [model-families-and-tuning.md](#las-model-families-and-tuning), strict GBNF JSON constraints break if `<think>...</think>` tokens emit into the constrained content stream. Either ensure the backend separates `reasoning_content` cleanly or disable thinking mode (`/no_think` / `--reasoning off`) on deterministic extraction/routing nodes.
   - Keep static system prompts identical across agent loops to maximize **Prefix / RadixAttention** prompt caching and slash Time-to-First-Token (TTFT).

---

## 4. Verification & RED Method Health Checks

1. **Service Health:** Confirm `GET http://127.0.0.1:5678/healthz` returns `{"status":"ok"}`.
2. **Container-to-Host Bridge Probe (Docker):**
   ```bash
   docker exec <n8n_container> wget -qO- http://host.docker.internal:11434/api/tags
   # or for LM Studio / llama-server:
   docker exec <n8n_container> wget -qO- http://host.docker.internal:1234/v1/models
   ```
3. **RED Method Audit Under Load:**
   - **Rate:** Workflows/min and LLM tokens/sec during active triggers.
   - **Errors:** Check for `ECONNREFUSED` (host binding), `ETIMEDOUT` (timeout < cold-load + prefill), `JavaScript heap out of memory` (raise `NODE_OPTIONS` or enable binary `filesystem` mode), and GPU OOM / WDDM paging (lower `N8N_CONCURRENCY_PRODUCTION_LIMIT`).
   - **Duration:** Measure TTFT + end-to-end execution latency before and after enabling prompt caching and pruning.


<a id="las-platform-tuning"></a>

# Cross-Platform Hardware Audit & OS Tuning Reference

Exact hardware discovery commands, live VRAM/UMA telemetry queries, driver/kernel optimizations, and platform-specific guardrails for **Windows**, **macOS**, **Linux**, and **ChromeOS**.

---

## 1. Windows (10 / 11)

### Hardware & Live VRAM Audit (PowerShell)

```powershell
# CPU, RAM, GPU inventory (ALWAYS verify Status/ConfigManagerErrorCode — Code 22 means disabled!)
Get-CimInstance Win32_Processor | Select-Object Name, NumberOfCores, NumberOfLogicalProcessors
Get-CimInstance Win32_ComputerSystem | Select-Object @{N='RAM_GB';E={[math]::Round($_.TotalPhysicalMemory/1GB,2)}}
Get-CimInstance Win32_VideoController | Select-Object Name, Status, ConfigManagerErrorCode, DriverVersion, @{N='VRAM_GB';E={[math]::Round($_.AdapterRAM/1GB,2)}}
Get-PnpDevice -Class Display | Select-Object Status, Problem, FriendlyName, InstanceId | Format-Table -AutoSize

# Real-time dedicated vs. shared VRAM (per adapter)
Get-Counter '\GPU Adapter Memory(*)\Dedicated Usage','\GPU Adapter Memory(*)\Shared Usage'

# Top per-process Dedicated VRAM consumers (critical before disabling Tier-1 apps)
(Get-Counter '\GPU Process Memory(*)\Dedicated Usage').CounterSamples |
  Where-Object { $_.CookedValue -gt 10MB } |
  Sort-Object CookedValue -Descending |
  ForEach-Object {
    $pidMatch = [regex]::Match($_.InstanceName, 'pid_(\d+)_')
    $procPid = if ($pidMatch.Success) { [int]$pidMatch.Groups[1].Value } else { 0 }
    $procName = (Get-Process -Id $procPid -ErrorAction SilentlyContinue).ProcessName
    [pscustomobject]@{ PID=$procPid; Process=$procName; Dedicated_MB=[math]::Round($_.CookedValue/1MB,1) }
  } | Format-Table -AutoSize
```

### Windows-Specific Optimization Rules

1. **WDDM Shared-RAM Eviction Prevention (Critical):**
   - Vulkan/DirectML/CUDA APIs frequently report *total minus small reserve* rather than *physically free* dedicated VRAM occupied by `dwm.exe` and desktop apps.
   - Always budget model + KV + overhead against: $\text{Safe Budget} = \text{Total Dedicated VRAM} - \text{Live Dedicated Usage} - 512\text{ MiB}$.
   - Monitor `\GPU Process Memory(*)\Shared Usage` during decode; if the LLM process climbs in `Shared Usage`, WDDM is paging weights over PCIe and tok/s will collapse 5–15×.
2. **Dynamic iGPU Redirection & Display Offload (Desktop PCs with Active iGPU + dGPU):**
   - **Check Active Status First:** Confirm the iGPU has `Status = OK` and `ConfigManagerErrorCode = 0`. If it shows `Code 22 (CM_PROB_DISABLED)`, it is disabled in Device Manager—do not assume software redirection will work; report it and use the hardware-acceleration disable fallback unless the user approves re-enabling it.
   - **Elevation Check Before Enabling Hardware:** Device Manager changes (`Enable-PnpDevice`) require Administrator elevation. Check `([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)` first; if `False`, never attempt to bypass UAC—give the user the exact Device Manager steps or Admin PowerShell command instead.
   - **Software Per-App Redirect (Monitor Still on dGPU):** In `HKCU\Software\Microsoft\DirectX\UserGpuPreferences`, set Win32 `.exe` paths and MSIX AUMIDs (`PackageFamilyName!AppId`) to `GpuPreference=1;` (*Power saving / iGPU*)—or force an exact GPU via `SpecificAdapter=<VEN>&<DEV>&<SUBSYS>;GpuPreference=1073741824;`—while pinning AI runtimes (`ollama.exe`, `LM Studio.exe`, `Bionic.exe`, `llama-server.exe`) to `GpuPreference=2;` (*High performance / dGPU*). Always verify live per-process LUID allocation via `\GPU Process Memory(*)\Dedicated Usage` and `Shared Usage` after launching the app.
   - **Full Hardware Display Offload (Best):** Connecting the monitor to the motherboard iGPU moves `dwm.exe` and `csrss.exe` off the discrete AI GPU too—reclaiming **0.7–2.0 GB** of dedicated VRAM automatically.
3. **Intel Hybrid P-Core / E-Core Thread Sizing:**
   - **Uniform non-HT cores (e.g., 8C/8T CPU):** Set `threads = physical_cores - 2` (leaves 2 cores for Windows scheduler + GPU driver).
   - **Hybrid Intel 12th–15th Gen (P-cores + E-cores):** Cap inference CPU threads strictly at **physical P-cores** (or `P-cores - 1`), never logical HT count or `P+E` total—E-cores cause barrier-synchronization stalls in GGML GEMV loops.
4. **Hardware-Accelerated GPU Scheduling (HAGS):**
   - Generally leave **Enabled** on Windows 11/modern drivers for desktop responsiveness alongside local servers. If mysterious prefill stutters or multi-GPU allocation friction occur, A/B test toggling HAGS off (`Settings > System > Display > Graphics > Default graphics settings`).
5. **PCIe ASPM & Power Plan:**
   - Set Power Plan → **PCI Express → Link State Power Management = Off** to prevent PCIe L0s/L1 wake latency during bursty inference or multi-GPU/eGPU transfers.
6. **Resizable BAR, Telemetry & Docker WSL2 GPU Passthrough:**
   - Verify ReBAR / Above 4G Decoding, PCIe link width, and thermal throttling with **`GPU-Z`** or **`HWiNFO64`** (and use **`Process Lasso`** if pinning hybrid CPU P-core affinity).
   - When running containerized local AI or n8n stacks via Docker Desktop (WSL2 backend), pass NVIDIA GPUs with `--gpus all` and bridge host Ollama/LM Studio via `host.docker.internal`.
7. **Windows PowerShell 5.1 Operational Guardrails:**
   - **No `&&` / `||`:** Use `;` and check `$LASTEXITCODE` / `$?`.
   - **UTF-8 Without BOM:** Never use `Set-Content -Encoding UTF8` on JSON/YAML configs (writes a BOM that breaks Node/Electron/Python parsers). Always use `[IO.File]::WriteAllText($path, $text, (New-Object Text.UTF8Encoding($false)))`.
   - **Detached, Non-Elevated GUI Restarts & AV Hygiene:** `[Environment]::SetEnvironmentVariable($k, $v, 'User')` broadcasts `WM_SETTINGCHANGE` (`"Environment"`) natively inside `.NET`—avoid compiling `Add-Type` C# P/Invoke in PowerShell scripts (spawning `csc.exe` from `powershell.exe` frequently trips antivirus System Watcher behavioral heuristics). Launch GUI apps via `& explorer.exe "<exe_or_shell_AppsFolder>"` so they stay detached and run non-elevated (preventing elevated-client rejection such as Hermes `client_elevated`).
   - **AV Blob-Scan Avoidance:** Never stream-read multi-GB model blobs directly on AV-monitored drives (e.g., Kaspersky `avpui`); inspect JSON manifests or HTTP APIs and use metadata-only `New-Item -ItemType HardLink`.

---

## 2. macOS (Apple Silicon & Intel)

### Hardware & Unified Memory Audit (Terminal)

```bash
# Chip, CPU cores (P/E), RAM, and GPU info
sysctl -n machdep.cpu.brand_string
sysctl hw.physicalcpu hw.logicalcpu hw.perflevel0.physicalcpu hw.perflevel1.physicalcpu 2>/dev/null
sysctl -n hw.memsize | awk '{printf "Total RAM: %.2f GB\n", $1/1024/1024/1024}'
system_profiler SPDisplaysDataType | grep -E "Chipset|Total Number of Cores|Metal"

# Memory pressure, current Metal wired cap, and GPU telemetry
memory_pressure | head -n 15
sysctl iogpu.wired_limit_mb
# Community TUI monitors: macmon (sudo-free CPU/GPU/ANE power+RAM) or asitop
macmon 2>/dev/null || sudo powermetrics -i 1000 -n 1 -s gpu_power
# Inspect IOAccelerator allocator stats
ioreg -r -d 1 -c IOAccelerator | grep -E "PerformanceStatistics|In use system memory|Alloc system memory"
```

### macOS Optimization Rules

1. **Overriding the Default Metal Wired-Memory Ceiling (`iogpu.wired_limit_mb`):**
   - macOS conservatively caps `recommendedMaxWorkingSetSize` at **~65%–75%** of unified memory (e.g., ~24 GB on 36 GB, ~48 GB on 64 GB). Models + KV caches exceeding this cap fail OOM or swap catastrophically.
   - Raise dynamically without disabling SIP (resets safely on reboot):
     ```bash
     # Always leave at least 4–8 GB (or ~12–15%) for macOS & WindowServer!
     # Example for 64 GB Mac -> 56 GB wired limit:
     sudo sysctl iogpu.wired_limit_mb=57344
     ```
   - Restart LM Studio / Ollama after changing `iogpu.wired_limit_mb` so runtimes re-read `recommendedMaxWorkingSetSize`.
2. **Backend Priority — Prefer MLX Over `llama.cpp` Metal on Apple Silicon:**
   - **Apple MLX (`mlx-lm` / LM Studio MLX runtime)** taps Apple's native unified-memory arrays and Accelerate/Metal kernels directly, frequently delivering **15%–30% higher tok/s** and leaner memory overhead than GGUF on Metal.
   - Use **`llama.cpp` (Metal)** when you need GGUF-only formats (`IQ4_XS`, K-quants), GBNF grammar constraints, or Ollama ecosystem compatibility.
   - **Verify Native ARM64 Python (Zero Rosetta Penalty):** Run `python3 -c "import platform; print(platform.machine())"` → must print `arm64` (never `x86_64`).
3. **CPU Thread Sizing (Fallback / Hybrid):**
   - Set threads strictly to **Performance cores** (`hw.perflevel0.physicalcpu`), excluding Efficiency cores.
4. **Zero-Copy Model Sharing on APFS:**
   - Use `cp -c <src> <dst>` (APFS copy-on-write clone) or `ln <src> <dst>` (hard-link on same volume) to share weights across tools with 0 extra disk bytes.
5. **Intel Macs (Legacy):**
   - Most Intel Macs lack competitive dGPU compute (no CUDA; deprecated OpenCL/Metal AMD GPUs). Run `llama.cpp` with AVX2 CPU SIMD or AMD Metal if supported, keeping models ≤ 7B–8B `Q4_K_M` within free RAM.

---

## 3. Linux (x86_64 & ARM64)

### Hardware, ReBAR & Per-Process VRAM Audit

```bash
# CPU, NUMA, RAM, swap, THP
lscpu | grep -E "Model name|Socket|Core|Thread|NUMA|Flags"
numactl --hardware 2>/dev/null
free -h
cat /sys/kernel/mm/transparent_hugepage/enabled

# Check GPU PCIe & Resizable BAR (look for large prefetchable Memory BAR, e.g., [size=8G/16G/24G] vs [size=256M])
lspci -vv | grep -A 25 -E "VGA|3D|Display" | grep -E "VGA|3D|Display|LnkSta:|Memory at"

# Per-process VRAM & multi-vendor GPU monitors:
nvtop                                       # Interactive multi-vendor GPU monitor (NVIDIA/AMD/Intel)
nvidia-smi                                  # NVIDIA summary + PIDs
nvidia-smi pmon -s um -c 1                  # NVIDIA per-PID VRAM/util
rocm-smi --showmeminfo vram                 # AMD ROCm VRAM
amdgpu_top -d                               # AMD detailed + processes
sudo intel_gpu_top -J -s 1000               # Intel Arc / Xe clients

# Vendor-agnostic Linux DRM per-process VRAM (AMD / Intel i915 & xe / modern drivers)
for pid in /proc/[0-9]*; do
  for fd in "$pid"/fdinfo/*; do
    if grep -q "drm-memory-vram" "$fd" 2>/dev/null; then
      p="${pid##*/}"
      comm=$(cat "$pid/comm" 2>/dev/null)
      vram=$(grep -m1 "drm-memory-vram" "$fd")
      echo "PID=$p ($comm): $vram"
    fi
  done
done | sort -u
```

### Linux Backend & Kernel Optimization Rules

1. **Optimal Compute Backend Selection:**
   - **NVIDIA:** Native CUDA (`-DGGML_CUDA=ON`, `-DCMAKE_CUDA_ARCHITECTURES="native"`), enable `nvidia-persistenced.service` to prevent cold driver init delays, set `GGML_CUDA_FORCE_MMQ=1` on Ada/Ampere when beneficial.
   - **AMD Radeon / Instinct:** ROCm/HIP (`-DGGML_HIP=ON`, explicit `-DGPU_TARGETS="gfx1100"` etc.); for unsupported consumer RDNA SKUs, test `HSA_OVERRIDE_GFX_VERSION` or use **Vulkan RADV** (`-DGGML_VULKAN=ON`), which is often faster and more stable on consumer Radeon cards.
   - **Intel Arc (Alchemist / Battlemage):** Compare **Vulkan (Mesa ANV)** vs. **Intel SYCL oneAPI (`-DGGML_SYCL=ON`)** via `llama-bench`—Vulkan has minimal setup overhead while SYCL/oneMKL excels on sustained prefill when oneAPI is installed.
2. **Firmware & PCIe:**
   - Enable **Above 4G Decoding** and **Resizable BAR** in BIOS; verify BAR size > 256 MB via `lspci -vv`.
3. **Kernel Memory & NUMA Tuning (Crucial for Hybrid Offload & Multi-CCD CPUs):**
   - **Transparent Huge Pages:** Set `madvise` (`echo madvise | sudo tee /sys/kernel/mm/transparent_hugepage/enabled`) to cut TLB misses on large `mmap` model weights.
   - **NUMA Binding:** On dual-socket or multi-CCD Ryzen/EPYC systems, pin the inference server to the NUMA node attached to the GPU's PCIe root: `numactl --cpunodebind=0 --membind=0 llama-server ...`.
   - **Reduce Swap Eagerness:** Set `sudo sysctl vm.swappiness=10` (avoid paging active weights to disk).
   - **Raise Memlock Limit:** In `systemd` units, set `LimitMEMLOCK=infinity` and `LimitNOFILE=65535`.
4. **Dual-GPU iGPU Redirection (Linux Hybrid Graphics):**
   - When both an active iGPU and discrete AI GPU are present (`ls /dev/dri/renderD*` shows multiple nodes), redirect browsers/Electron apps to the iGPU via `env DRI_PRIME=0` (or `MESA_VK_DEVICE_SELECT=<igpu_ven:dev>`) in `~/.local/share/applications/<app>.desktop`, while pinning local AI servers to the discrete GPU (`CUDA_VISIBLE_DEVICES`, `HIP_VISIBLE_DEVICES`, `GGML_VK_VISIBLE_DEVICES`).
5. **Docker GPU Passthrough (Linux Containers for Ollama, vLLM, SGLang, n8n):**
   - **NVIDIA:** Install `nvidia-container-toolkit` and launch with `--gpus all`.
   - **AMD ROCm:** Pass both kernel fusion and DRI device nodes: `--device=/dev/kfd --device=/dev/dri --group-add video --group-add render`.
   - **Intel Arc (Vulkan / SYCL):** Pass `--device=/dev/dri` (plus `render` group) and verify `vulkaninfo` inside the container.
6. **Systemd Persistence (Ollama / `llama-server`):**
   - Never hand-edit `/usr/lib/systemd/system/ollama.service`; use `sudo systemctl edit ollama` to create `/etc/systemd/system/ollama.service.d/override.conf` with `[Service]` `Environment="..."` lines, then `sudo systemctl daemon-reload && sudo systemctl restart ollama`.
5. **Zero-Copy Sharing:** Use `ln <src> <dst>` (POSIX hard-link on ext4/XFS/Btrfs) or `cp --reflink=auto` (Btrfs/XFS reflink).

---

## 4. ChromeOS (Crostini Linux Container)

### Hardware & Container Audit (Inside Crostini Terminal)

```bash
lscpu | grep -E "Architecture|Model name|CPU\(s\)|Flags"
free -h
zramctl 2>/dev/null || cat /proc/swaps
glxinfo -B 2>/dev/null | grep -E "Device|Accelerated|OpenGL renderer"
vulkaninfo --summary 2>/dev/null | grep -E "deviceName|driverName"
```

### ChromeOS Reality Check & Optimization Rules

1. **GPU Virtualization Caveat (`virgl` / `venus`):**
   - Crostini runs inside the `termina` VM and exposes host graphics via **VirGL** (OpenGL) or **Virtio-GPU Venus** (Vulkan graphics). These virtualized layers are built for GUI/graphics rendering and generally **do not expose full GGML compute queues**—attempting GPU offload inside Crostini typically fails or silently falls back to software **`llvmpipe`** (slower than pure CPU).
   - **Rule:** Default local LLM inference in Crostini to **native CPU SIMD** (`AVX2` / `AVX-512` on Intel/AMD Chromebooks; `NEON` / `dotprod` on ARM Chromebooks) unless `vulkaninfo` + `llama-bench` empirically prove hardware compute speedup over CPU.
   - Still keep `chrome://flags/#crostini-gpu-support` enabled for smooth Linux GUI apps if needed.
2. **Anti-`zram` Thrashing Budget (Most Critical ChromeOS Bottleneck):**
   - ChromeOS compresses RAM into `zram` dynamically. Streaming multi-GB LLM tensors through `zram` pegs the CPU on continuous decompression and collapses decode to < 0.5 tok/s.
   - **Strict Sizing Guide:** Keep `Model Weights + KV Cache + 1.5 GB headroom` strictly inside **uncompressed** Crostini RAM:
     - **8 GB Chromebook (~4.5–5.5 GB usable in Crostini):** Cap at **1B–3B/4B** `Q4_K_M` or `IQ4_XS` with `contextLength = 4096–8192`, KV `q8_0`.
     - **16 GB Chromebook (~10–12 GB usable in Crostini):** Cap at **7B–8B** `Q4_K_M` (or 12B `IQ4_XS` with tight 4K–8K context and closed tabs).
3. **Host Chrome Browser Memory Hygiene:**
   - ChromeOS prioritizes Chrome browser tabs and will evict Crostini VM pages into `zram` under pressure.
   - Before running local models, enable Chrome **Memory Saver** (`chrome://settings/performance`), close heavy tabs/PWAs or discard idle tabs via `chrome://discards`, and close unused Android/ARC++ apps.
4. **Thread Capping:**
   - Explicitly cap `LLAMA_ARG_THREADS` / `--threads` to **physical cores** (or `vCPUs / 2` on hyperthreaded Intel Chromebooks) so ChromeOS Ash UI remains responsive during inference.
5. **Compositor Safety:**
   - **NEVER** disable GPU hardware acceleration on the ChromeOS Ash browser/compositor (breaks system rendering). Only reclaim GPU/RAM inside Crostini Electron apps (`.desktop` `--disable-gpu`) and ask before touching secondary Linux browsers installed inside Crostini.

