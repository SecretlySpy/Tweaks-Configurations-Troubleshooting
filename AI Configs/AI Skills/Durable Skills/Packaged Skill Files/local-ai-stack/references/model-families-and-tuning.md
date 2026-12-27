# Open-Weight Model Families — Architectures, Sampling & Community Tuning

Official model-card defaults and `r/LocalLLaMA` / `llama.cpp` engineering playbooks for tuning major open-weight LLM families locally. Always combine these model-specific settings with hardware memory budgets from [inference-methodology.md](./inference-methodology.md).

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


