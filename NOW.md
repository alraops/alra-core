# NOW — Active Focus & Sprint Priorities

> **Updated:** `2026-12-27` · Keep this file short (read alongside `README_AI_HANDOFF.md` at the start of every new single-task chat).

## Top 3 Active Priorities
1. **Shipping & Distribution (`ALRA v5.0`):** Push real public outputs across `MOGGY` (slow-living content), `OYELO` (free audio news), and `PODIO` (women's sports audio-first) instead of unshipped private drafts.
2. **Production Studio Reliability (`eve v1.198.0` + `eitri v2.112.29` + `RunPod`):** Shipped `eve v1.198.0` (Dual-Brain Orchestrator routing complex SFW to Gemini `3.8-flash`/`3.1-pro-preview`, strict NSFW cloud firewall + `RunPod vLLM`/`Qwen-VL 72B` vision hooks, multi-ref `refs[:4]` image inspection, and lossless `Run Again` WIP retry context preservation across backend + `Eve.app`) on top of `v1.197.7`–`v1.197.4` and `eitri v2.112.29` (`135.6 MB` `WebKit.WebContent`). Note: RunPod `qwen_vl_72b` and `runpod_vllm.json` endpoints are wired in code and await explicit user provisioning approval when ready.
3. **Ecosystem & Session Workflow Hygiene:** Operate on **1 Task = 1 Fresh Chat** anchored on Git-tracked `README_AI_HANDOFF.md` files, keeping WIP clean (finish/merge `Hovering` `v1.147.0` WIP cleanly when resuming `Hovering`).

## Active Uncommitted / In-Flight WIP Note
- **`Hovering` (`v1.0.8` -> `v1.147.0` spec WIP):** Has active uncommitted changes (`nemo-mascot` animated mascot & UI updates) — do not overwrite or reset without reviewing first.
- **`eitri`:** `.seidr/learning/EFFECTS.jsonl` has local telemetry delta (left unstaged).
