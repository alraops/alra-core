# NOW — Active Focus & Sprint Priorities

> **Updated:** `2026-12-28` · Keep this file short (read alongside `README_AI_HANDOFF.md` at the start of every new single-task chat).

## Top 3 Active Priorities
1. **Shipping & Distribution (`ALRA v5.0`):** Push real public outputs across `MOGGY` (slow-living content), `OYELO` (free audio news), and `PODIO` (women's sports audio-first) instead of unshipped private drafts.
2. **Production Studio Reliability (`eve v1.199.6` + `eitri v2.120.9` + `RunPod`):** Shipped `eve v1.199.6` (Custom-Local heavy SFW Gemini escalation without local model ID bleed, background session-reconcile cold-`9B` spike elimination, and Dispatch `OLLAMA_CONTEXT_LENGTH=8192`; `366 passed` pytest, `855` SEIDR, synced live to Dispatch `:8787`), on top of `v1.199.5` (Ops/Resource/Process follow-through guard, Dispatch SSH `process_inspector`, RunPod telemetry awareness removing `.blender-mcp` false pause, `eitri v2.120.9` 2.5D playbook parity).
3. **Ecosystem & Session Workflow Hygiene:** Operate on **1 Task = 1 Fresh Chat** anchored on Git-tracked `README_AI_HANDOFF.md` files, keeping WIP clean (finish/merge `Hovering` `v1.147.0` WIP cleanly when resuming `Hovering`).

## Active Uncommitted / In-Flight WIP Note
- **`Hovering` (`v1.0.8` -> `v1.147.0` spec WIP):** Has active uncommitted changes (`nemo-mascot` animated mascot & UI updates) — do not overwrite or reset without reviewing first.
- **`eitri`:** `.seidr/learning/EFFECTS.jsonl` has local telemetry delta (left unstaged).
