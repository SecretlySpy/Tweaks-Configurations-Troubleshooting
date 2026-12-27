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

Apply [inference-methodology.md](./inference-methodology.md) directly to n8n workflow orchestration:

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
   - **Reasoning Model Caveat (Qwen 3/3.5, DeepSeek-R1, Gemma 4):** As documented in [model-families-and-tuning.md](./model-families-and-tuning.md), strict GBNF JSON constraints break if `<think>...</think>` tokens emit into the constrained content stream. Either ensure the backend separates `reasoning_content` cleanly or disable thinking mode (`/no_think` / `--reasoning off`) on deterministic extraction/routing nodes.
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
