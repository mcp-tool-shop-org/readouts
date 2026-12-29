# Container & runtime layer
_Docker + NVIDIA Container Toolkit + WSL2 GPU passthrough; base images; CUDA toolkit; what changes inside a container (the "Docker" lane)_ · wave 9 · 2026-09-07 · [‹ catalog index](README.md)

15 findings · 7 load-bearing · 15 verified.

| Kind | Finding | Claim | Metric | Applies to | Conf | ✓ |
|------|---------|-------|--------|------------|------|---|
| analog | CNCF Container Device Interface (CDI) | Runtime-agnostic device package via JSON/YAML specs; does not invent a new gpu-container decisive axis. |  | docker; nvidia-ctk; gpu-container | ●●● | ✓ |
| docs | Docker container run — CDI devices | CDI on by default for Linux; place via --device=<fully-qualified CDI name>. |  | docker; nvidia-ctk; gpu-container | ●●● | ✓ |
| analog | Kubernetes Resource Quotas — GPU capacity caps | Hard requests.nvidia.com/gpu caps are absolute. |  | docker; nvidia-ctk; gpu-container | ●●● | ✓ |
| docs | NVIDIA CTK specialized configs — IMEX channels | NVIDIA_IMEX_CHANNELS requests host IMEX channels; CDI validates channel nodes. |  | docker; nvidia-ctk; gpu-container | ●●● | ✓ |
| docs | nvidia-container-toolkit v1.20.0 release | IMEX channel validation in CDI/JIT-CDI; application-profile CDI hook limiting EGL/Vulkan to assigned GPUs. |  | docker; nvidia-ctk; gpu-container | ●●● | ✓ |
| constraint | Even on Linux, UVM oversubscription is wrong for decode | On-demand page-migrated UVM collapses effective bandwidth by orders of magnitude — fatal for bandwidth-bound decode. | up to 100x variation; ~8-10 -> ~1 GB/s at 2x oversub; random to hundreds of KB/s | linux; windows-wsl2 | ●●● | ✓ |
| constraint | No CUDA UVM oversubscription on Windows/WSL2 | Full managed-memory oversubscription is unavailable on Windows native and WSL2 by driver design (WDDM). | cudaDevAttrConcurrentManagedAccess == 0 on Windows/WSL/Tegra | windows-wsl2 | ●●● | ✓ |
| gotcha | cuda-128-minimum-for-sm120-image | On Blackwell sm_120 the in-image CUDA toolkit must be >=12.8 or compute fails ('device kernel image is invalid') even though nvidia-smi reports a higher CUDA and runs fine. | CUDA 12.8 = minimum toolkit for Blackwell sm_120 | in-container | ●●● | ✓ |
| constraint | devel-image-required-for-cudaMemcpy-bench | A cudaMemcpy bandwidth benchmark must be compiled with nvcc, which only exists in the nvidia/cuda:*-devel image — :base (libcudart only) and :runtime (+ CUDA shared libs) cannot compile it. | base=libcudart only; runtime=+CUDA shared libs; devel=+nvcc/headers/static libs | in-container | ●●● | ✓ |
| technique | layered-container-and-wsl2-detection-order | Detect in-container via /.dockerenv and /proc/1/cgroup FIRST; detect WSL2 via 'microsoft' in /proc/version — but record both as independent booleans because a Docker container on WSL2 inherits 'microsoft' from the host kernel. | signals: /.dockerenv, /proc/1/cgroup tokens (docker/containerd/lxc), /proc/version 'microsoft' | windows-wsl2 | ●●● | ✓ |
| technique | nvidia-smi-and-driver-injected-from-host | nvidia-smi and the GPU driver libraries are NOT in the container image — the NVIDIA Container Toolkit injects them from the host at `--gpus all`, along with /dev/nvidia* device nodes. | injects /dev/nvidia*, /dev/nvidiactl, /dev/nvidia-uvm + host driver libs at --gpus all | in-container | ●●● | ✓ |
| gotcha | wsl2-pinned-memory-cap-biases-htod-bandwidth | Under WSL2, cudaHostAlloc/cudaMallocHost (pinned host memory) is severely capped (user reports failure around ~300MB vs multiple GB on native Linux), and Unified/Managed Memory is unsupported — a host-to-device bandwidth bench that allocates a large pinned buffer will fail or silently fall back to slower pageable memory. | ~300MB pinned ceiling (WSL2 report) vs multi-GB native; pinned HtoD ~5.8 vs pageable ~2.3 GB/s | windows-wsl2 | ●●· | ✓ |
| constraint | wsl2-host-driver-stub-and-gpus-all-only | Under WSL2 the GPU is reached through WDDM with the Windows host driver stubbed as libcuda.so via /usr/lib/wsl/lib; you must never install a Linux GPU driver in WSL, and only `--gpus all` is supported (no per-index GPU selection). | only --gpus all supported on WSL2; libcuda stub at /usr/lib/wsl/lib | windows-wsl2 | ●●● | ✓ |
| benchmark | wsl2-host-interaction-overhead-tag-the-vantage | WSL2 adds host-interaction overhead vs native Linux even when GPU kernel time is identical — one report measured ~73% slower application-level frame time (19ms vs 11ms) — so every in-container/WSL2 bandwidth/latency number must be labeled with its vantage, not presented as bare-host truth. | ~73% slower app-level frame time under WSL2 (19ms vs 11ms); kernel time ~equal | in-container | ●●· | ✓ |
| gotcha | consumer-blackwell-wsl2-init-and-cudagraph-bug | On consumer Blackwell (RTX 5090 sm_120) under WSL2, pre-2.7.0 WSL crashed CUDA graph capture with cudaErrorUnknown and nvidia-cdi-refresh races driver init ~11s into boot; WSL2 2.7.0 + CUDA 12.8 is the known-good baseline, with documented systemd workarounds. | WSL2 2.7.0 fix; nvidia-cdi-refresh race ~11s; ExecStartPre sleep 45s; --enforce-eager ~8x throughput loss | windows-wsl2 | ●●● | ✓ |

## Detail

### CNCF Container Device Interface (CDI) · `directional` · analog
**Runtime-agnostic device package via JSON/YAML specs; does not invent a new gpu-container decisive axis.**
Runtime-agnostic device package via JSON/YAML specs; does not invent a new gpu-container decisive axis.
- **Applies to:** docker; nvidia-ctk; gpu-container · **Confidence:** high · **Rig relevance:** 4/5
- **Design implication:** Hold-with-limit
- **Verify:** verdict=confirmed | STUDY-028 Verifier ✅
- **Sources:** [CNCF Container Device Interface (CDI)](https://github.com/cncf-tags/container-device-interface) — SUPPORTED

### Docker container run — CDI devices · `directional` · docs
**CDI on by default for Linux; place via --device=<fully-qualified CDI name>.**
CDI on by default for Linux; place via --device=<fully-qualified CDI name>.
- **Applies to:** docker; nvidia-ctk; gpu-container · **Confidence:** high · **Rig relevance:** 4/5
- **Design implication:** Deepens package/place
- **Verify:** verdict=confirmed | STUDY-028 Verifier ✅
- **Sources:** [Docker container run — CDI devices](https://docs.docker.com/reference/cli/docker/container/run/) — SUPPORTED

### Kubernetes Resource Quotas — GPU capacity caps · `directional` · analog
**Hard requests.nvidia.com/gpu caps are absolute.**
Hard requests.nvidia.com/gpu caps are absolute.
- **Applies to:** docker; nvidia-ctk; gpu-container · **Confidence:** high · **Rig relevance:** 4/5
- **Design implication:** Refuse false-green over-admit
- **Verify:** verdict=confirmed | STUDY-028 Verifier ✅
- **Sources:** [Kubernetes Resource Quotas — GPU capacity caps](https://kubernetes.io/docs/concepts/policy/resource-quotas/) — SUPPORTED

### NVIDIA CTK specialized configs — IMEX channels · `directional` · docs
**NVIDIA_IMEX_CHANNELS requests host IMEX channels; CDI validates channel nodes.**
NVIDIA_IMEX_CHANNELS requests host IMEX channels; CDI validates channel nodes.
- **Applies to:** docker; nvidia-ctk; gpu-container · **Confidence:** high · **Rig relevance:** 4/5
- **Design implication:** Deepens package/place
- **Verify:** verdict=confirmed | STUDY-028 Verifier ✅
- **Sources:** [NVIDIA CTK specialized configs — IMEX channels](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/docker-specialized.html) — SUPPORTED

### nvidia-container-toolkit v1.20.0 release · `directional` · docs
**IMEX channel validation in CDI/JIT-CDI; application-profile CDI hook limiting EGL/Vulkan to assigned GPUs.**
IMEX channel validation in CDI/JIT-CDI; application-profile CDI hook limiting EGL/Vulkan to assigned GPUs.
- **Applies to:** docker; nvidia-ctk; gpu-container · **Confidence:** high · **Rig relevance:** 4/5
- **Design implication:** CTK 1.20 currency; Vulkan A4/A6 Cloudflare omit separately
- **Verify:** verdict=confirmed | STUDY-028 Verifier ✅
- **Sources:** [nvidia-container-toolkit v1.20.0 release](https://github.com/NVIDIA/nvidia-container-toolkit/releases) — SUPPORTED

### Even on Linux, UVM oversubscription is wrong for decode · `load-bearing` · constraint
**On-demand page-migrated UVM collapses effective bandwidth by orders of magnitude — fatal for bandwidth-bound decode.**
NVIDIA's own oversubscription blog reports performance can vary up to 100x; on-demand migration falls from ~8-10 GB/s to ~1 GB/s at 2x oversubscription, and random access drops to a few hundred KB/s — vs the hundreds of GB/s decode needs. Chien et al. measured basic UM 9-14x slower than explicit even before oversubscription; GPUVM (2024) confirms stock demand-paging is a known bottleneck being re-engineered. Decode is bandwidth-bound (the Memory Wall).
- **Applies to:** linux; windows-wsl2 · **Metric:** up to 100x variation; ~8-10 -> ~1 GB/s at 2x oversub; random to hundreds of KB/s · **Confidence:** high · **Rig relevance:** 5/5
- **Design implication:** Explicit declared placement beats blind demand-paging decisively even where UVM exists — confirms the architecture, not just the platform constraint.
- **Verify:** verdict=confirmed | NVIDIA blog author corrected to Garg & Sakharnykh (was 'Chien/Markidis'); content + magnitudes confirmed.
- **Sources:** [Improving GPU Memory Oversubscription Performance (NVIDIA Technical Blog)](https://developer.nvidia.com/blog/improving-gpu-memory-oversubscription-performance/) — Garg & Sakharnykh (NVIDIA) 2021; up to 100x; ~1 GB/s at 2x oversub; SUPPORTED ; [Performance Evaluation of Advanced Features in CUDA Unified Memory](https://arxiv.org/abs/1910.09598) — Chien, Peng & Markidis 2019; 9-14x slower; SUPPORTED ; [AI and Memory Wall](https://arxiv.org/abs/2403.14123) — Gholami et al. 2024; decode bandwidth-bound; SUPPORTED

### No CUDA UVM oversubscription on Windows/WSL2 · `load-bearing` · constraint
**Full managed-memory oversubscription is unavailable on Windows native and WSL2 by driver design (WDDM).**
NVIDIA's CUDA-on-WSL guide states verbatim that Full Managed Memory is unavailable on Windows native and WSL2 'for the foreseeable future' and warns of reduced performance / high host-memory use. The CUDA C++ Programming Guide formalizes the split: Linux allows managed-memory oversubscription; Windows/WSL/Tegra do not (cudaDevAttrConcurrentManagedAccess == 0), and such devices cannot allocate more managed memory than physical VRAM (oversubscription needs CC 6.0+ page faulting).
- **Applies to:** windows-wsl2 · **Metric:** cudaDevAttrConcurrentManagedAccess == 0 on Windows/WSL/Tegra · **Confidence:** high · **Rig relevance:** 5/5
- **Design implication:** Explicit, declared placement is the ONLY honest route on the target platform — this is NOT 'Docker VRAM overflow'. The whole product positioning rests here, and it is primary-sourced.
- **Verify:** verdict=confirmed | NVIDIA docs quoted verbatim by the oracle; both mistral + granite SUPPORT=YES. Strongest-verified finding in the study.
- **Sources:** [CUDA on WSL User Guide (NVIDIA)](https://docs.nvidia.com/cuda/wsl-user-guide/index.html) — NVIDIA 2025; no managed-memory oversubscription; SUPPORTED ; [CUDA C++ Programming Guide — Unified/System Memory + Oversubscription](https://docs.nvidia.com/cuda/cuda-programming-guide/) — NVIDIA 2025; Linux yes / Windows-WSL no; SUPPORTED

### cuda-128-minimum-for-sm120-image · `load-bearing` · gotcha
**On Blackwell sm_120 the in-image CUDA toolkit must be >=12.8 or compute fails ('device kernel image is invalid') even though nvidia-smi reports a higher CUDA and runs fine.**
nvidia-smi shows the MAXIMUM CUDA version the HOST DRIVER supports (driver API), which is decoupled from the toolkit (cudart/nvcc) baked into the image. A new-enough host driver will make nvidia-smi succeed in any container, masking the fact that an old image (e.g. CUDA 12.4) cannot generate or load sm_120 kernels. The minimum toolkit with sm_120 codegen/runtime support is CUDA 12.8. A profiler that only checks nvidia-smi will think the rig is healthy, then the cudaMemcpy/kernel bench fails at launch with cudaErrorNoKernelImageForDevice / 'device kernel image is invalid'.
- **Applies to:** in-container · **Metric:** CUDA 12.8 = minimum toolkit for Blackwell sm_120 · **Confidence:** high
- **Design implication:** The profiler must check the IMAGE's CUDA toolkit version (e.g. from cudart / `nvcc --version` / the CUDA_VERSION env) independently of nvidia-smi, and assert >=12.8 for sm_120. On mismatch, emit a structured error distinguishing 'image toolkit too old for this GPU' from 'driver too old' — do not silently produce a bandwidth number from a fallback path.
- **Verify:** verdict=confirmed-with-fixes | a source NOT_SUPPORTED (flagged); oracle retrieval + family-different (mistral + granite)
- **Sources:** [Discrepancy in NVIDIA-SMI and Driver Version, CUDA Installation Issues](https://forums.developer.nvidia.com/t/discrepancy-in-nvidia-smi-and-driver-version-cuda-installation-issues/304136) — NVIDIA Developer Forums 2024; NOT_SUPPORTED ; [RTX 5090 D v2 (Blackwell SM_120): MMQ CUDA kernel crash — device kernel image is invalid](https://github.com/ollama/ollama/issues/14374) — ollama / community 2025; SUPPORTED

### devel-image-required-for-cudaMemcpy-bench · `load-bearing` · constraint
**A cudaMemcpy bandwidth benchmark must be compiled with nvcc, which only exists in the nvidia/cuda:*-devel image — :base (libcudart only) and :runtime (+ CUDA shared libs) cannot compile it.**
NVIDIA's official container-image layering: base = bare minimum (libcudart) to run a pre-built CUDA app; runtime = base + all CUDA-toolkit shared libraries; devel = runtime + compiler toolchain (nvcc), debugging tools, headers, and static libraries. To compile-and-run a cudaMemcpy / bandwidthTest-style bench inside the container you need devel (nvcc + headers + runtime). If the profiler ships a precompiled bench binary instead, :runtime suffices; if it compiles at build time, the Dockerfile build stage needs devel even if the final stage is slimmer (multi-stage).
- **Applies to:** in-container · **Metric:** base=libcudart only; runtime=+CUDA shared libs; devel=+nvcc/headers/static libs · **Confidence:** high
- **Design implication:** Project Dockerfile FROM should be nvidia/cuda:12.8.x-devel-ubuntu22.04 (or newer, >=12.8 for sm_120). If slimming the final image, use a multi-stage build: compile the bench in a devel stage, copy the binary into a runtime stage. Do not pick :base — it lacks even the full toolkit libs the bench links against.
- **Verify:** verdict=confirmed-with-fixes | oracle retrieval + family-different (mistral + granite)
- **Sources:** [Container images — NVIDIA Cloud Native Products documentation](https://nvidia.github.io/container-wiki/toolkit/container-images.html) — NVIDIA 2024; base=libcudart; runtime=+shared libs; devel=+nvcc+headers+static; SUPPORTED ; [difference between runtime tag and devel tag — nvidia/container-images/cuda issue #45](https://gitlab.com/nvidia/container-images/cuda/-/issues/45) — NVIDIA / community 2020; PARTIAL

### layered-container-and-wsl2-detection-order · `load-bearing` · technique
**Detect in-container via /.dockerenv and /proc/1/cgroup FIRST; detect WSL2 via 'microsoft' in /proc/version — but record both as independent booleans because a Docker container on WSL2 inherits 'microsoft' from the host kernel.**
Reliable container detection: presence of /.dockerenv, OR docker/containerd/lxc tokens in /proc/1/cgroup (or /proc/self/cgroup). Caveat: under cgroup v2 the cgroup path may no longer contain 'docker', so /.dockerenv is the more robust primary signal; systemd-detect-virt --container is a fallback. WSL2 detection: /proc/version (and /proc/sys/kernel/osrelease) contains 'microsoft'/'WSL2'. The trap (confirmed by git-credential-manager #1813): a container running under Docker Desktop's WSL2 backend ALSO has 'microsoft' in /proc/version because it shares the WSL2 host kernel — so the two conditions are NOT mutually exclusive. The profiler genuinely lives in 'in-container AND under-WSL2' and both flags change the measurement (toolkit injection + WDDM caveats), so it must store both, not pick one.
- **Applies to:** windows-wsl2 · **Metric:** signals: /.dockerenv, /proc/1/cgroup tokens (docker|containerd|lxc), /proc/version 'microsoft' · **Confidence:** high
- **Design implication:** profile.json platform block should carry separate fields: in_container (bool), container_runtime (docker|containerd|null), under_wsl2 (bool), wsl2_version (string). Order checks container-first so logging/labels are correct, but never use container-detection to SUPPRESS the WSL2 flag — both caveats apply simultaneously and both gate the bandwidth interpretation.
- **Verify:** verdict=confirmed-with-fixes | oracle retrieval + family-different (mistral + granite)
- **Sources:** [GCM Misidentifies Docker Containers Running on WSL2 Due to /proc/version](https://github.com/git-ecosystem/git-credential-manager/issues/1813) — git-credential-manager / community 2022; SUPPORTED ; [How to Check if a Process is Running Inside a Docker Container (/proc/self/cgroup, /.dockerenv)](https://www.codestudy.net/blog/how-to-check-if-a-process-is-running-inside-docker-container/) — community 2023; PARTIAL

### nvidia-smi-and-driver-injected-from-host · `load-bearing` · technique
**nvidia-smi and the GPU driver libraries are NOT in the container image — the NVIDIA Container Toolkit injects them from the host at `--gpus all`, along with /dev/nvidia* device nodes.**
At `docker run --gpus all`, the nvidia-container-runtime (a wrapper around runC, registered in /etc/docker/daemon.json) inserts a prestart hook that calls nvidia-container-cli (libnvidia-container) to mount host driver libraries and create /dev/nvidia*, /dev/nvidiactl, /dev/nvidia-uvm inside the container. nvidia-smi itself is provided by the host driver package, not the image. Consequence: the profiler can call nvidia-smi inside ANY of base/runtime/devel as long as `--gpus all` was passed and the toolkit is installed on the host. If nvidia-smi is missing in-container, the failure is a toolkit/registration problem (host-side), not a base-image choice.
- **Applies to:** in-container · **Metric:** injects /dev/nvidia*, /dev/nvidiactl, /dev/nvidia-uvm + host driver libs at --gpus all · **Confidence:** high
- **Design implication:** The profiler should treat a missing nvidia-smi or empty /dev/nvidia* as a 'GPU not injected' platform error (toolkit not installed / `--gpus all` omitted / wrong runtime in daemon.json), distinct from a CUDA-version error. Probe /dev/nvidiactl existence and `nvidia-smi -L` as the first GPU-presence gate before any bandwidth bench.
- **Verify:** verdict=confirmed-with-fixes | oracle retrieval + family-different (mistral + granite)
- **Sources:** [Architecture Overview — NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/arch-overview.html) — NVIDIA 2024; SUPPORTED ; [nvidia/cuda Docker Hub overview & NVIDIA Container Toolkit docs](https://hub.docker.com/r/nvidia/cuda) — NVIDIA 2024; PARTIAL

### wsl2-pinned-memory-cap-biases-htod-bandwidth · `load-bearing` · gotcha
**Under WSL2, cudaHostAlloc/cudaMallocHost (pinned host memory) is severely capped (user reports failure around ~300MB vs multiple GB on native Linux), and Unified/Managed Memory is unsupported — a host-to-device bandwidth bench that allocates a large pinned buffer will fail or silently fall back to slower pageable memory.**
NVIDIA's CUDA-on-WSL guide states Full Managed (Unified) Memory is unavailable on Windows-native and thus WSL2, pinned system memory is limited, and concurrent CPU/GPU access is unsupported. A community report (NVIDIA forum) puts the practical cudaHostAlloc ceiling around 300MB in WSL2 before allocation fails, where native Linux handles many GB; NVIDIA's njuffa confirms max pinned memory is an OS-internal property (WDDM here), not a CUDA constant. Pinned vs pageable matters a lot for the number: pinned HtoD is ~2x+ faster than pageable (NVIDIA's data-transfer blog: ~5.8 vs ~2.3 GB/s on one GPU). So an honest profiler measuring 'PCIe host-to-device GB/s' inside WSL2 must control the buffer size and the pinned/pageable mode, or it will report a pageable-fallback number and call it PCIe bandwidth.
- **Applies to:** windows-wsl2 · **Metric:** ~300MB pinned ceiling (WSL2 report) vs multi-GB native; pinned HtoD ~5.8 vs pageable ~2.3 GB/s · **Confidence:** medium
- **Design implication:** The bandwidth bench should: (a) request a modest pinned buffer (e.g. <=128MB) so cudaHostAlloc succeeds under WSL2; (b) check the cudaHostAlloc return code and, on failure, either shrink or fall back to pageable AND set a 'pinned_fallback: pageable' flag in profile.json; (c) tag each bandwidth figure with the allocation mode and the in-container/WSL2 vantage so the +/-10% receipt is honest; never publish a pageable-fallback figure as the pinned PCIe ceiling. Do NOT rely on Unified Memory for any probe under WSL2.
- **Verify:** verdict=confirmed-with-fixes | oracle retrieval + family-different (mistral + granite)
- **Sources:** [CUDA on WSL User Guide](https://docs.nvidia.com/cuda/wsl-user-guide/index.html) — NVIDIA 2024; Unified Memory unsupported; pinned memory limited; SUPPORTED ; [cudaHostAlloc limitations in WSL2](https://forums.developer.nvidia.com/t/cudahostalloc-limitations-in-wsl2/142288) — NVIDIA Developer Forums (user 'hardvark') 2021; ~300MB pinned ceiling in WSL2; SUPPORTED ; [How to Optimize Data Transfers in CUDA C/C++](https://developer.nvidia.com/blog/how-optimize-data-transfers-cuda-cc/) — Mark Harris, NVIDIA 2012; pinned ~5.8 GB/s vs pageable ~2.3 GB/s; SUPPORTED

### wsl2-host-driver-stub-and-gpus-all-only · `supporting` · constraint
**Under WSL2 the GPU is reached through WDDM with the Windows host driver stubbed as libcuda.so via /usr/lib/wsl/lib; you must never install a Linux GPU driver in WSL, and only `--gpus all` is supported (no per-index GPU selection).**
NVIDIA's CUDA-on-WSL guide: the Windows host CUDA driver is stubbed inside WSL2 as libcuda.so; do NOT install any Linux display/GPU driver in WSL2; bare-metal tools live at /usr/lib/wsl/lib (e.g. /usr/lib/wsl/lib/nvidia-smi). With the NVIDIA Container Toolkit on WSL2, only `--gpus all` works — multi-GPU filtering by index is not available. This means the profiler cannot assume standard /usr/lib/x86_64-linux-gnu driver paths and cannot select a specific GPU by index on this rig. The path also implies the libcuda.so the bench links against comes from the WSL stub, so version checks should consider /usr/lib/wsl/lib.
- **Applies to:** windows-wsl2 · **Metric:** only --gpus all supported on WSL2; libcuda stub at /usr/lib/wsl/lib · **Confidence:** high
- **Design implication:** Profiler must (a) not attempt per-GPU-index selection on WSL2 (single-GPU assumption is fine for this rig anyway); (b) ensure /usr/lib/wsl/lib is on the library/PATH search when resolving nvidia-smi/libcuda; (c) never recommend installing a Linux driver in its setup docs; (d) record driver source as 'WSL stub (host WDDM)' in the platform block.
- **Verify:** verdict=confirmed | oracle retrieval + family-different (mistral + granite)
- **Sources:** [CUDA on WSL User Guide](https://docs.nvidia.com/cuda/wsl-user-guide/index.html) — NVIDIA 2024; --gpus all only; /usr/lib/wsl/lib stub; SUPPORTED

### wsl2-host-interaction-overhead-tag-the-vantage · `supporting` · benchmark
**WSL2 adds host-interaction overhead vs native Linux even when GPU kernel time is identical — one report measured ~73% slower application-level frame time (19ms vs 11ms) — so every in-container/WSL2 bandwidth/latency number must be labeled with its vantage, not presented as bare-host truth.**
NVIDIA forum (pinned-memory thread) and the WSL guide together establish that GPU kernel execution under WSL2 is expected to match native, but anything crossing the WDDM/host boundary (transfers, allocations, submission latency) can be markedly slower; a cited case shows ~73% higher per-frame application time under WSL2 (19ms vs 11ms) on identical hardware. This is exactly the regime a host-to-device PCIe bandwidth and small-copy-latency probe measures. The profiler's stated honesty contract (+/-10% receipt, refuse below 1 tok/s) is only honest if the receipt carries the vantage label, because the same rig can read meaningfully different transfer numbers in-container/WSL2 vs bare host.
- **Applies to:** in-container · **Metric:** ~73% slower app-level frame time under WSL2 (19ms vs 11ms); kernel time ~equal · **Confidence:** medium
- **Design implication:** profile.json must stamp every bandwidth/latency measurement with vantage = 'wsl2-container' (and WSL2 version + container runtime). Do not extrapolate a bare-host number from a WSL2 measurement. Where possible, run a fixed warm-up + multiple iterations and report median +/- spread so the +/-10% receipt reflects measured variance in THIS vantage rather than an assumed native figure.
- **Verify:** verdict=confirmed | oracle retrieval + family-different (mistral + granite)
- **Sources:** [What are the pinned memory limitations on CUDA for WSL2?](https://forums.developer.nvidia.com/t/what-are-the-pinned-memory-limitations-on-cuda-for-wsl2/255472) — NVIDIA Developer Forums (incl. NVIDIA 'njuffa') 2023; ~73% slower app time (19ms vs 11ms); pinned cap is OS-dependent; SUPPORTED ; [CUDA on WSL User Guide — performance caveats](https://docs.nvidia.com/cuda/wsl-user-guide/index.html) — NVIDIA 2024; SUPPORTED

### consumer-blackwell-wsl2-init-and-cudagraph-bug · `watch` · gotcha
**On consumer Blackwell (RTX 5090 sm_120) under WSL2, pre-2.7.0 WSL crashed CUDA graph capture with cudaErrorUnknown and nvidia-cdi-refresh races driver init ~11s into boot; WSL2 2.7.0 + CUDA 12.8 is the known-good baseline, with documented systemd workarounds.**
Confirmed in microsoft/WSL #14452: CUDA graph capture failed with cudaErrorUnknown during capture on RTX 5090 + WSL2 before WSL 2.7.0; the workaround was vLLM --enforce-eager (disables CUDA graphs) at ~8x throughput loss. Two boot races: nvidia-cdi-refresh probes CUDA devices ~11s into boot and races Blackwell driver init (mask it by symlinking nvidia-cdi-refresh.path and.service to /dev/null + daemon-reload); CUDA services need ExecStartPre=/bin/sleep 45 to avoid racing dxgkrnl init. With WSL2 2.7.0 + CUDA 12.8, the rig is stable (issue reports ~140 tok/s Qwen3-14B-AWQ with full graphs). A measuring tool that runs at boot or that uses CUDA graphs can intermittently fail or hang on this exact rig class if the environment is below baseline.
- **Applies to:** windows-wsl2 · **Metric:** WSL2 2.7.0 fix; nvidia-cdi-refresh race ~11s; ExecStartPre sleep 45s; --enforce-eager ~8x throughput loss · **Confidence:** high
- **Design implication:** Profiler should (a) read WSL2 version and warn/lower confidence if < 2.7.0 on sm_120; (b) avoid CUDA-graph-dependent probes for the bandwidth bench (use plain cudaMemcpy timing) so it is immune to the graph-capture bug; (c) catch cudaErrorUnknown around any graph use and degrade gracefully rather than hang; (d) document the nvidia-cdi-refresh mask + ExecStartPre sleep 45 in setup notes if the profiler is ever run as a boot service; (e) if it cannot confirm a known-good environment, emit a low-confidence receipt rather than a falsely precise number.
- **Verify:** verdict=confirmed-with-fixes | oracle retrieval + family-different (mistral + granite)
- **Sources:** [WSL2 2.7.0 enables CUDA graph capture on RTX 5090 (Blackwell sm_120) — nvidia-cdi-refresh fix documented](https://github.com/Microsoft/WSL/issues/14452) — microsoft/WSL community 2025; WSL2 2.7.0; ~11s boot race; sleep 45; ~8x throughput loss; ~140 tok/s Qwen3-14B-AWQ after fix; SUPPORTED ; [CUDA on WSL User Guide — WDDM mode / supported GPUs](https://docs.nvidia.com/cuda/wsl-user-guide/index.html) — NVIDIA 2024; Pascal+; R495+ driver; WDDM only; SUPPORTED

