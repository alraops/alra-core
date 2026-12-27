# NOW — Active Focus & Sprint Priorities

> **Updated:** `2026-12-27` · Keep this file short (read alongside `README_AI_HANDOFF.md` at the start of every new single-task chat).

## Top 3 Active Priorities
1. **Shipping & Distribution (`ALRA v5.0`):** Push real public outputs across `MOGGY` (slow-living content), `OYELO` (free audio news), and `PODIO` (women's sports audio-first) instead of unshipped private drafts.
2. **Production Studio Reliability (`eve v1.198.2` + `eitri v2.113.4` + `RunPod`):** Shipped `eve v1.198.2` (provisioned and verified both cold-start RunPod Serverless endpoints via `test_endpoint.py` — `eve-qwen-vl-72b` `x6nl4mevv3tet4` on `AMPERE_80` `$2.99/hr` active / `$0` idle serving `Qwen/Qwen2.5-VL-72B-Instruct-AWQ`, and `eve-qwen3-32b-nsfw` `6i03vh1py5c4rv` on `AMPERE_48` `$1.22/hr` active / `$0` idle serving `noneUsername/Qwen3-32B-abliterated-awq` — wired `~/.eve/runpod_media.json` + `~/.eve/runpod_vllm.json` on Main & Dispatch, raised cold-start HTTP timeouts to `240s`; live RunPod balance `$6.51`) building on `v1.198.1` (light vs. deep research + Gemini coding-plan review + `custom` local-first prefs), `v1.198.0` (Dual-Brain Orchestrator + multi-ref `refs[:4]` + lossless `Run Again`), and **`eitri v2.113.4`** (SFW-default `🔒 SFW` / `🍑 Peach` UI toggle updating in-place + **24/24 Wave 4 SFW Midjourney library ingested** into `Cast_Vault/_processed_library`: `5,573` total catalog packs, `10,184` pose bodies / `9,365` modularized headless, `12,685` faces/heads, all age & ethnicity gaps filled leaving only optional `comic_bodies` at `676` vs `3,952`).
3. **Ecosystem & Session Workflow Hygiene:** Operate on **1 Task = 1 Fresh Chat** anchored on Git-tracked `README_AI_HANDOFF.md` files, keeping WIP clean (finish/merge `Hovering` `v1.147.0` WIP cleanly when resuming `Hovering`).

## Active Uncommitted / In-Flight WIP Note
- **`Hovering` (`v1.0.8` -> `v1.147.0` spec WIP):** Has active uncommitted changes (`nemo-mascot` animated mascot & UI updates) — do not overwrite or reset without reviewing first.
- **`eitri`:** `.seidr/learning/EFFECTS.jsonl` has local telemetry delta (left unstaged).
