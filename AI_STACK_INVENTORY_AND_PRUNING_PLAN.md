# AI Stack Inventory, Escalation Rules & Cleanup Plan

> **Maintained Under:** `/Users/Main/projects/Advanced Vibe Coding/ALRA-core/`
> **Date:** `2026-12-31` (`eve v1.227.1` / `eitri v2.124.0` Verified Live Audit)
> **Status:** Complete live audit across **Dispatch**, **Main**, **`/Volumes/Extreme SSD`**, **RunPod Serverless**, and **Cloud APIs**. **Tier 1 (`29.5 GB`) + Tier 2 (`32.5 GB`) = `62 GB` were PURGED on `2026-12-31` (`AI Models` shrunk `81 GB -> 19 GB`; Extreme SSD free space `705Gi -> 767Gi`).** Only Tier 3 optional items remain on standby.

---

## 1. Active Routing Stack (`eve v1.227.1`)

| Mode / Lane | Primary Engine | Fallback / Escalation | Strictly Blocked |
| :--- | :--- | :--- | :--- |
| **NSFW (`🍑 Peach Mode`) Chat** | **RunPod `6i03vh1py5c4rv`** (`noneUsername/Qwen3-32B-abliterated-awq`, scale-to-zero) | Dispatch local (`josiefied-qwen2.5-7b-abliterated-v2:latest`) offline/budget only | Gemini, OpenRouter |
| **NSFW Media (Images / Video)** | **RunPod** (`p9adw08mgvk3u6` Lustify v7 / Flux, `8mvn1m1i69b5pk` Wan 2.2 14B) | Finished renders archived/backed up to Cloudflare R2 | Gemini, Runway, OpenRouter |
| **SFW (`☕ Coffee Mode`) Orchestration** | **Dispatch `qwen2.5:7b`** (`4.68 GB`, `$0`, 90s keep-alive, `8192` ctx) | Escalates to **Gemini** on complexity/RAM triggers; **OpenRouter (`openrouter/free`)** if Gemini unavailable | N/A |
| **SFW Media (Images / Video / Voice)** | **Subscriptions first:** Gemini Nano Banana / Veo (`gemini-omni-1.2-flash`), **Runway** (`gen4_turbo`), **ElevenLabs**, Midjourney (UI package) | **OpenRouter** -> Main SSD (`z-image-turbo` / utilities) -> RunPod (`flux` / `wan22_14b`, never `lustify`) | Local/RunPod NSFW (`lustify`) |

---

## 2. Exact SFW Escalation Thresholds (`qwen2.5:7b` $\rightarrow$ Gemini)

Implemented deterministically in [orchestrator_policy.py](file:///Users/Main/projects/Advanced%20Vibe%20Coding/eve/slices/provider_router/orchestrator_policy.py) + `coding_review.py` + `resource_manager.py`:

| Condition in Code | Routes To | Concrete Trigger Examples |
| :--- | :--- | :--- |
| Casual chat, short file/text ops (`< 220` chars), light lookups (`< 220` chars), routine metric formatting | **`qwen2.5:7b` (Local)** | *"Check Dispatch RAM and swap"*, *"Summarize notes"*, *"Quick lookup"* |
| Short coding plans (`< 340` chars, no heavy arch keywords) | **`7B` Draft + Gemini Review** | Step-by-step fix outline passed to `review_coding_plan_with_gemini` |
| **Deep Research & Comparisons** | **`gemini-3.1-pro-preview`** | `deep research`, `market analysis`, `competitive landscape`, `vs.` comparisons, or `research` `>= 160` chars |
| **Architecture & Heavy Coding** | **`gemini-3.1-pro-preview`** | `task_type` in `architecture` / `deep_code` / `planning`, or coding `>= 260` chars / `refactor` / `migration` / `system design` |
| **COO Strategy, Utilization/Audit, Variance & Multi-Step Plans** | **`gemini-3.8-flash`** | `strategy`, `roadmap`, `coo briefing`, `variance report`, `utilization`, `audit`, `venture`, or prompts `>= 340` chars |
| **Failure Diagnosis & Recovery** | **`gemini-3.8-flash`** | `why did it fail`, `retry`, `stuck`, recent turn errors, or failed WIP jobs |
| **SFW Vision (Images)** | **`gemini-3.8-flash`** | Any SFW turn with image attachments |
| **Dispatch Memory / Concurrency Spill** | **Gemini (`openrouter` backup)** | Dispatch RAM $\ge 68\%$, swap avoidance while another model is loaded, or concurrent active local turn |

> [!IMPORTANT]
> **Fact Check on Gemini Free Tier vs. `$258` GCP Credits:**
> - **Not `15,000` calls/day:** Google AI Studio does **not** guarantee `15,000 RPD` on the Free Tier (exact per-model RPM/RPD limits change over time and live exclusively at [Google AI Studio Rate Limits](https://aistudio.google.com/rate-limit)). Do **not** assume `15,000/day`.
> - **Free Tier vs. Your `$258` GCP Credits:** Attaching a Google Cloud Billing account (`$258` eligible GCP credits) immediately upgrades that AI Studio project to **Paid Tier 1** — **Free Tier allowances stop on that billing-linked project**, and every Gemini call meters against your `$258` credits (while enabling Paid Tier privacy so Google does not train on prompts).
> - **How to pair both cleanly:** Keep **Project A (no billing linked)** if you want `$0` Free Tier rate-limited Flash/Flash-Lite, and **Project B (billing linked with `$258` credits)** for Paid Tier 1 Pro (`gemini-3.1-pro-preview`) and privacy. Currently `eve` reads a single `gemini` key slot in `keys.json` — linking billing to that key spends directly out of your `$258` credits cleanly, while unlinking keeps it strictly `$0` Free Tier with OpenRouter `openrouter/free` as overflow backup.
> - **OpenRouter SFW Fallback:** Dispatch `model_prefs.json` already sets `text_model: "openrouter/free"`, and `catalog.py` sorts OpenRouter fallback cheapest-first (`openrouter/free` $\rightarrow$ `google/gemma-4-26b-a4b-it:free` $\rightarrow$ `openrouter/auto` $\rightarrow$ `mistralai/mistral-nemo`).

---

## 3. Complete AI Model & Endpoint Inventory

### A. Dispatch Mac (`100.112.181.103` — `16 GB` RAM, `~9.4 GB` AI Storage)

| Model / Engine | Exact Path / ID | Size | Observed Usage | Decision |
| :--- | :--- | :--- | :--- | :--- |
| **`qwen2.5:7b`** | `~/.ollama/models/.../library/qwen2.5/7b` | `4.68 GB` (`4.4 GB` blob) | Active primary SFW orchestrator | **KEEP** |
| **`ggml-large-v3-turbo-q5_0.bin`** | `~/.eve/whisper/ggml-large-v3-turbo-q5_0.bin` | `547 MB` | Active bilingual EN/ES Whisper STT | **KEEP** |
| **`eve-kokoro`** | `~/.eve/eve-kokoro` | `145 MB` | Active offline 8-lang Kokoro TTS | **KEEP** |
| **`josiefied-qwen2.5-7b-abliterated-v2`** | `~/.ollama/models/.../goonsai/josiefied-qwen2.5-7b-abliterated-v2` | `4.68 GB` (`4.4 GB` blob) | Offline NSFW fallback (`0 MB` RAM when idle; now behind RunPod `32B`) | **KEEP (Offline Fallback) or Optional Delete (`-4.4 GB`)** |

---

### B. Main Mac Studio Internal (`~/.eve` — `36 GB` RAM)

| Model / Engine | Exact Path | Size | Observed Usage | Decision |
| :--- | :--- | :--- | :--- | :--- |
| **`eve-kokoro`** | `~/.eve/eve-kokoro` | `145 MB` | Local desktop TTS helper (`~/.ollama` is `12 KB`, empty) | **KEEP** |

---

### C. External SSD (`/Volumes/Extreme SSD/ALRA Studio/AI Models/` — `81 GB` Total)

#### Candidates for Deletion (Unused / Replaced by RunPod, Gemini, Runway, or Duplicate Checkpoints)

| Tier | Item & Exact Path | Size | Why Unused / Replaced | Decision |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1** | `AI Models/ollama` (`qwen2.5-coder:14b` AWQ blob `sha256-c1e6...`) | **`8.4 GB`** | No Ollama daemon runs on Main (`ollama_ps=offline`); coding uses Gemini/Antigravity/`7B` | **DELETE (`-8.4 GB`)** |
| **Tier 1** | `AI Models/models/lustify-v2-sdxl` | **`6.7 GB`** | Explicitly bypassed; all Lustify runs route to RunPod `p9adw08mgvk3u6` (`999` Main + `20` Dispatch runs) | **DELETE (`-6.7 GB`)** |
| **Tier 1** | `AI Models/models/ip-adapter-sdxl` + `controlnet-openpose-sdxl` + `controlnet-depth-sdxl` | **`7.9 GB`** (`3.2` + `2.4` + `2.3 GB`) | SDXL ControlNet / IP-Adapter weights only used with local SDXL (`realvis`/`lustify`) | **DELETE (`-7.9 GB`)** |
| **Tier 1** | `AI Models/models/realvis-v5-sdxl` + `hf_cache/...RealVisXL_V5.0_Lightning` | **`6.5 GB`** | SFW stills now route to Gemini / Runway / Midjourney (`z-image-turbo-4bit` remains for local fallback) | **DELETE (`-6.5 GB`)** |
| **Tier 2** | `AI Models/repos/ACE-Step-1.5/checkpoints/acestep-v15-xl-turbo` | **`19.0 GB`** | Duplicate XL variant alongside active `acestep-v15-turbo` (`4.5 GB`) + `5Hz-lm-1.7B` (`3.5 GB`) | **DELETE (`-19.0 GB`)** *(keep `turbo` `4.5 GB`)* |
| **Tier 2** | `AI Models/models/wan2.2-ti2v-5b-mlx-8bit` + `wan_prompt_cache` + `models/loras/wan22` + `hf_cache/...Wan2.2...` | **`~13.5 GB`** | Slow local MLX fallback; SFW video routes to Gemini Veo / Runway & NSFW video to RunPod `eve-wan22` | **DELETE (`-13.5 GB`)** *(unless offline $0 video needed)* |
| **Tier 3** | `AI Models/models/z-image-turbo-4bit` | **`5.6 GB`** | Local fast SFW stills fallback (`mflux`) — zero need if cloud-only SFW stills | **Optional Delete (`-5.6 GB`)** |

**Reclaimable Disk Summary:**
- **Tier 1 Safe Immediate Cleanup:** **`29.5 GB`** freed with zero loss of RunPod/Gemini/ElevenLabs/Runway/ACE-Step functionality.
- **Tier 1 + Tier 2 Cleanup:** **`62.0 GB`** freed on Extreme SSD (shrinking `AI Models` from `81 GB` $\rightarrow$ **`~19 GB`**).

#### Active Local Utilities to KEEP on Extreme SSD

| Item & Exact Path | Size | Role in `eitri` / `eve` |
| :--- | :--- | :--- |
| `repos/ACE-Step-1.5` *(without `xl-turbo`)* | `~11.0 GB` | Active local neural music/vocals (`lofi.generate_acestep`: `turbo` + `5Hz-lm-1.7B` + `vae`) |
| `hf_cache/models--mlx-community--chatterbox-turbo-8bit` + `S3TokenizerV2` | `1.2 GB` | Local expressive cue-tagged speech fallback (`chatterbox_tts.py`) |
| `tools/rife-ncnn-vulkan-20221029-macos` | `526 MB` | Active `60fps` video frame interpolation |
| `models/birefnet-matting` | `469 MB` | Active `BiRefNet` cutout background removal (`deconstruct_forge.py`) |
| `tools/realesrgan`, `depth_anything_v2_small`, `ultralytics`, `tools/deep-filter`, `HTDemucs`, `luts/`, `bin/alra-ai` | `~245 MB` | Active lightweight post-processing (`4x` upscale, depth, stem split, denoise, LUTs) |

---

### D. RunPod Cloud (`5` Serverless Endpoints + `100 GB` Volume `jx5dj4zo7q`)

All endpoints run `workersMin: 0` (`$0/hr` idle compute); only network volume `jx5dj4zo7q` (`100 GB` in `EU-RO-1`) carries recurring storage charges. Live balance/lifetime spend checked earlier: `$2.58` balance / `$12.16` lifetime spend.

| Endpoint ID | Name | GPUs | Jobs Completed | Status | Decision |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`6i03vh1py5c4rv`** | `eve-qwen3-32b-nsfw` | `A40` / `RTX A6000` | `42` (`10` failed) | `1 ready / 1 idle` | **KEEP (Primary NSFW Chat)** |
| **`p9adw08mgvk3u6`** | `eve-comfyui` | `RTX 4090` (`vol: jx5dj4zo7q`) | `1,105` (`Lustify`, `Flux`, `Anime`) | `2 ready / 2 idle` | **KEEP (Primary Lustify / Flux)** |
| **`8mvn1m1i69b5pk`** | `eve-wan22` | `RTX 4090` (`vol: jx5dj4zo7q`) | `47` (`0` failed) | `2 ready / 2 idle` | **KEEP (NSFW / Heavy Wan 2.2 14B Video)** |
| **`x6nl4mevv3tet4`** | `eve-qwen-vl-72b` | `A100 80GB` | `6` (`0` failed) | `1 ready / 1 idle` | **KEEP (Private NSFW Vision QC)** |
| **`66uup6swntk80b`** | `eve-latentsync` | `RTX 4090` (`vol: jx5dj4zo7q`) | `3` (`0` failed) | `0 ready / 1 throttled` | **CANDIDATE TO DELETE** (rarely used, shares volume `jx5dj4zo7q`) |

---

### E. Cloud API Subscriptions (`eve` / `eitri`)

| Provider | Key Status (`dispatch`) | Used For |
| :--- | :--- | :--- |
| **Google Gemini (`AIza...`)** | Configured | Heavy SFW reasoning (`3.8-flash` / `3.1-pro-preview`), Vision, SFW image/Veo video |
| **OpenRouter (`sk-or-...`)** | Configured | SFW text (`openrouter/free` / cheapest) & image/video fallback |
| **RunPod (`rpa_...`)** | Configured | NSFW `32B` chat, NSFW Lustify/Wan2.2 rendering, NSFW `72B` Vision |
| **Runway** | **Not yet configured** | SFW Gen-4 Turbo video priority once Keychain/env key is added |
| **ElevenLabs** | **Not yet configured** | SFW Voice TTS / SFX priority once Keychain/env key is added |
| **Midjourney** | Subscription (No API) | Turnkey prompt packages generated for web UI paste |

---

## 4. Ready-to-Run Deletion Staging Commands (Run Only When You Approve)

> [!CAUTION]
> **Nothing below has been executed.** Approve **Tier 1**, **Tier 2**, or **Specific Items** before deleting.

### Option 1 — Delete Tier 1 Unused SSD Weights (`29.5 GB` freed, Zero Risk)
```bash
rm -rf \
  "/Volumes/Extreme SSD/ALRA Studio/AI Models/ollama" \
  "/Volumes/Extreme SSD/ALRA Studio/AI Models/models/lustify-v2-sdxl" \
  "/Volumes/Extreme SSD/ALRA Studio/AI Models/models/realvis-v5-sdxl" \
  "/Volumes/Extreme SSD/ALRA Studio/AI Models/hf_cache/hub/models--SG161222--RealVisXL_V5.0_Lightning" \
  "/Volumes/Extreme SSD/ALRA Studio/AI Models/models/ip-adapter-sdxl" \
  "/Volumes/Extreme SSD/ALRA Studio/AI Models/models/controlnet-openpose-sdxl" \
  "/Volumes/Extreme SSD/ALRA Studio/AI Models/models/controlnet-depth-sdxl"
```

### Option 2 — Delete Tier 2 Cloud-Replaced / Duplicate Weights (`+32.5 GB` freed = `62.0 GB` total)
```bash
rm -rf \
  "/Volumes/Extreme SSD/ALRA Studio/AI Models/repos/ACE-Step-1.5/checkpoints/acestep-v15-xl-turbo" \
  "/Volumes/Extreme SSD/ALRA Studio/AI Models/models/wan2.2-ti2v-5b-mlx-8bit" \
  "/Volumes/Extreme SSD/ALRA Studio/AI Models/wan_prompt_cache" \
  "/Volumes/Extreme SSD/ALRA Studio/AI Models/models/loras/wan22" \
  "/Volumes/Extreme SSD/ALRA Studio/AI Models/hf_cache/hub/models--SarthakRawool--Wan2.2-TI2V-5B-MLX-8bit-LowMem"
```

### Option 3 — Delete Rare RunPod Lip-Sync Endpoint (`66uup6swntk80b`) & Optional Dispatch Fallback (`4.4 GB`)
```bash
# RunPod eve-latentsync (only if you do not need RunPod lip-sync):
runpodctl serverless delete 66uup6swntk80b

# Dispatch offline abliterated 7B fallback (only if you want RunPod 32B-only for NSFW with 0 offline fallback):
ssh dispatch@100.112.181.103 "ollama rm goonsai/josiefied-qwen2.5-7b-abliterated-v2:latest"
```
