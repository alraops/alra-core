# Before vs. After Architecture Impact Report (`v1.224.0` + ALRA v5.0 Roadmap)

> **Date:** `2026-12-31` · **Live Commit Deployed:** `eve` `0405c858` (`spec_revision: v1.224.0`)  
> **Hosts & Devices Verified:** Dispatch Mac mini (`16.0 GB` RAM, `100.112.181.103:8787`), Main Mac Studio (`36.0 GB` RAM, `Eve.app`), iPhone 17 Pro Max (`EveIOSApp.app` installed via Xcode/devicectl)  
> **Companion Docs:** [TOOL_INVENTORY_ALRA_V5.md](file:///Users/Main/projects/Advanced%20Vibe%20Coding/ALRA-core/TOOL_INVENTORY_ALRA_V5.md) · [COO_AND_VENTURE_SPECS_V5.md](file:///Users/Main/projects/Advanced%20Vibe%20Coding/ALRA-core/COO_AND_VENTURE_SPECS_V5.md)

---

## 1. What Is Live Today vs. Next Phase

- **Live & Verified Now (`v1.224.0` on Dispatch, Main `Eve.app`, and `EveIOSApp.app` on iPhone):**
  1. **Gemini Demoted to SFW Backup:** Dispatch `~/.eve/resource_prefs.json` flipped `"offload_mode": "coo"` -> `"auto"`. Local Ollama (`qwen2.5:7b`) handles standard turns first; Gemini only runs on explicit selection or SFW escalation/fallback.
  2. **Persistent `🍑 Peach Mode`:** Client UI state (`isPeachModeActive`) travels end-to-end (`EveClient.swift` -> `gateway_app.py` -> `provider_router`), keeping NSFW turns locked on local abliterated `josiefied-qwen2.5-7b-abliterated-v2` even after scrolling past the 16-message history window, while `☕ Coffee Mode` remains the sole exit trigger.
  3. **Cloud Token Ledger + Gemini SSE Telemetry:** `provider_router` emits Gemini `on_meta` events and logs `promptTokenCount` / `candidatesTokenCount` + estimated USD into `external_ai_tasks.jsonl`.
  4. **COO Synergy, A/B Feedback & Expansion Engine:** `coo_synergies` + `coo_experiments` SQLite tables in `~/.eve/progress.db`, `eve_coo_synergy_upsert`, `eve_coo_experiment_record`, rich milestone states (`todo | in_progress | blocked | done` + `next_action` + `success_metric`), `FRIDAY` cadence check, and stage-gated expansion readiness inside `eve_coo_briefing`.
- **Next Build Phase (Headless Venture Workflow Nodes from `COO_AND_VENTURE_SPECS_V5.md`):**
  - `mimir_scrape` + `composite_summarize`, `tts_render` (Spanish Edge Neural + pitch), `eve_stock_ingest_commons` (emotion-tagged CC0), `web_publish` (`cf` CLI), `health_verify`, live `distribution` uploaders, `analytics_ingest`, `campeona` live sports scoreboard & athlete bio nodes, `learning_digest`, and `eve_plot_board`.

---

## 2. Scenario-by-Scenario Comparison (Before vs. After)

| Scenario | Before (Observed Behavior) | Now (`v1.224.0` Live) | Full Target (Once Phase-2 Workflow Nodes Are Built) |
|---|---|---|---|
| **A. Routine SFW Chat & Voice** | `offload_mode="coo"` sent almost every turn to `gemini-3.1-flash-lite` (`~1.1–3.7s`), bypassing local AI and unlogged in spend totals. | Runs on **Local Ollama `qwen2.5:7b` first** (`7.56s` measured warm on Dispatch) at `$0` cloud cost; Gemini triggers only as SFW backup/heavy escalation with token spend logged. | Identical local-first speed (`<8s` text, `~0.35s/turn` warm Kokoro TTS), zero interference from background scraping/publishing jobs. |
| **B. Long NSFW / `🍑 Peach Mode` Chat (>16 turns)** | Once `🍑` scrolled out of the 16-message history window, Dispatch misclassified the chat as SFW studio traffic and leaked explicit turns to Gemini. | Both macOS `Eve.app` and iPhone `EveIOSApp.app` forward `peach_mode: true` (`isPeachModeActive`) on every turn -> **locked to local `josiefied-7b`** until you trigger `☕ Coffee Mode`. | Same strict air-gap; never touches external AI on NSFW regardless of thread length. |
| **C. Multi-Site Venture Run (`OYELO` / `Campeona`)** | **0** saved workflows on Dispatch (`~/.eve/workflows` absent). Automating scraping, summarizing, images, TTS, publishing, and checks meant Eve's conversational LLM looping tool-by-tool in chat. | Architecture & tool inventory locked; COO plan milestones track `todo` vs `in_progress` vs `next_action` vs `success_metric`. | **Deterministic background DAG** runs on schedule: SHA-256 skip (`$0` / milliseconds if unchanged) -> batched Gemini SFW summary -> `$0` tag-matched CC0 image -> Spanish TTS -> `cf` deploy -> Mimir health verify. Chat brain sleeps at `0` roundtrips. |
| **D. MOGGY 8h Sleep Video & Merch** | Manual/disconnected generation across chats with no unified SKU/affiliate ledger. | Spec & Eitri Layer Studio capability mapped (`cutout.remove_background` + `vision.composite` + `vision.fast_8h` + `soundscape.sleep_master`). | Layered scene + real cat cutouts + rain/candle render queued to Main idle / RunPod, packaged with FTC-safe merch links, and synced back to COO metrics. |
| **E. LOPTR Creative / Plot & Hovering Lab** | Writing/game specs scattered without live plot-hole status in COO briefings or fighting-game hitbox templates. | `eve_coo_briefing` surfaces stage-gated expansion readiness so tools don't bloat prematurely. | `eve_plot_board` syncs acts/beats/open threads into Eitri `writing` & `storyboard_stage` and flags stalled arcs in COO briefings. |
| **F. Newsletter / Landing Page Iteration & Cross-Promo** | No structured ledger linking campaign metrics back to future copy/UI decisions or cross-venture promos. | **`eve_coo_experiment_record` + `coo_synergies` live:** wins/losses generate explicit `KEEP:` / `AVOID:` playbook rules and cross-promo hooks inside `eve_coo_briefing`. | Automated `analytics_ingest` feeds Cloudflare/YouTube/podcast CTR & retention directly into A/B outcomes with zero manual entry. |

---

## 3. Baseline Hardware Telemetry & RAM / Performance Impact

### 3.1 Measured Live Memory Footprint (`2026-12-31`)
- **Dispatch Mac mini (`16.0 GB` = `17,179,869,184 bytes` physical RAM):**
  - `eve` FastAPI gateway (`.venv/bin/python3`): **`~119.6 MB` RSS** (`122,432 KB`)
  - `ollama serve`: **`~50.8 MB` RSS** (`52,048 KB`)
  - Loaded `qwen2.5:7b` (`llamacpp`, `100% GPU`, `8192` ctx): **`~4.72 GB` RSS** (`4.9 GB` in `ollama ps`; `4.7 GB` Q4 model on disk)
  - `josiefied-qwen2.5-7b-abliterated-v2:latest` on disk: **`4.7 GB`** (`~4.9 GB` when loaded; swaps against `qwen2.5:7b` on 16 GB)
  - `eve-kokoro` binary (`186 KB`) + ONNX/DB weights (`~116 MB` total on disk): unloads cleanly after idle timeout.
- **Main Mac Studio (`36.0 GB` = `38,654,705,664 bytes` physical RAM):**
  - `/Applications/Eve.app`: **`~525.6 MB` RSS** (`538,240 KB`)
  - `/Applications/Bifrost.app`: **`~163.7 MB` RSS** (`167,632 KB`)
  - `/Applications/Hovering Lab.app`: **`~163.8 MB` RSS** (`167,776 KB`)

### 3.2 Concrete RAM Savings & Speedups

| Area | RAM Impact | Latency / Performance Impact | Basis |
|---|---|---|---|
| **Live Now (`v1.224.0`): COO Synergy + A/B Engine** | **`~0 MB` persistent overhead** (SQLite tables in `~/.eve/progress.db`, opened per call) | **`<15 ms`** extra SQLite query time inside `eve_coo_briefing`; replaces slow LLM prompt re-reading of all docs | Observed code/DB architecture (`coo_synergy.py`) |
| **Live Now (`v1.224.0`): Persistent `peach_mode` + Local-First Fix** | **Avoids `~4.9 GB` accidental mid-chat swap/reload** between `qwen2.5:7b` and `josiefied-7b` + eliminates double-hop cloud safety-refusal retries | Eliminates failed cloud roundtrip + cold local reload (`~15–40s` penalty when `qwen2.5:7b` had to evict cleanly for `josiefied`) | Measured `4.72 GB` RSS on Dispatch + live SSH verification (`7.56s` warm `qwen2.5:7b`) |
| **Live Now (`v1.224.0`): Cloud Token Ledger** | **`~0 MB`** (append-only JSONL line in `external_ai_tasks.jsonl`) | **`<1 ms`** per Gemini turn | Observed `external_cost_ledger.py` |
| **Phase 2 (Headless DAG Nodes Replacing Chat Loops)** | Saves **`~4.9 GB`** LLM footprint + **`~0.8–1.5 GB`** concurrent WebKit (`mimir`)/ffmpeg contention during user chat when background runs execute off-peak (`keep_alive` unloads Ollama cleanly) | Unchanged scraped sites short-circuit via SHA-256 in **`<0.2s`** (vs `15–60s+` browser + LLM multi-step loop); batched SFW Gemini summary runs in **`~1.5–4s`** (measured `arena_outcomes.jsonl`: `1.13s–3.70s`) instead of multiple sequential local 7B turns (`~13–77s` each) | Measured Dispatch `ollama ps` + live `arena_outcomes.jsonl` & scheduler logic |

---

## 4. Ecosystem Sync Verification (`Yggdrasil`)
- **`eve` (`v1.224.0`, `0405c858`):** Committed, pushed to `origin/main`, synced to Dispatch (`100.112.181.103:8787`, `/health` OK, `offload_mode="auto"`), **rebuilt & installed `/Applications/Eve.app`** on Main, **rebuilt & installed `EveIOSApp.app` (`studio.alra.eve.ios`)** onto connected iPhone 17 Pro Max.
- **Sibling Yggdrasil Repos Audited (`eitri`, `Bifrost`, `Hovering-Lab`, `grimnir`, `seidr`, `huginn-munnin`, `agy-eve-bridge`):** None hardcode `offload_mode`, `peach_mode`, or static `eve_coo_*` tool schemas (`0` hardcoded matches found); `eitri` (`:8815`), `Bifrost` (`:8794`, `v2.3.2`), and `Hovering Lab` (`:8796`, `v1.1.1`) discover new Eve tools dynamically via MCP/HTTP and require no sibling code patch for `v1.224.0`.
