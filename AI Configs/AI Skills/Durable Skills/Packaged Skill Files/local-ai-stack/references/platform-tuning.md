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
