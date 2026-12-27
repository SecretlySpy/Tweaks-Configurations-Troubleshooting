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
   - **GBNF:** Enforces context-free JSON/tool grammars directly at token sampling (separate `<think>` blocks first on reasoning models; see [model-families-and-tuning.md](./model-families-and-tuning.md)).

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
