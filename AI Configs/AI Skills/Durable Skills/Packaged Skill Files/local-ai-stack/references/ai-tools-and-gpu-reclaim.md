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
- **n8n (Self-Hosted AI Workflow Orchestrator):** See dedicated playbook [n8n-local-ai.md](./n8n-local-ai.md) for Docker/Node setup, `host.docker.internal` bridging, Queue Mode vs. SQLite, concurrency-to-VRAM caps, pruning, binary `filesystem` mode, Qdrant RAG, and GBNF/`<think>` rules.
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

Always run the OS hardware & per-process VRAM audit from [platform-tuning.md](./platform-tuning.md) **first** to check both (1) whether an active iGPU is present alongside a discrete AI GPU and (2) which processes actually consume dGPU VRAM.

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
