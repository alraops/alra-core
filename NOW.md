# NOW — Active Focus & Sprint Priorities

> **Updated:** `2026-12-28` · Keep this file short (read alongside `README_AI_HANDOFF.md` at the start of every new single-task chat).

## Top 3 Active Priorities
1. **Shipping & Distribution (`ALRA v5.0`):** Push real public outputs across `MOGGY` (slow-living content), `OYELO` (free audio news), and `PODIO` (women's sports audio-first) instead of unshipped private drafts.
2. **Production Studio Reliability (`eve v1.200.0` + `eitri v2.121.0` + `RunPod`):** Shipped `eitri v2.121.0` (purged legacy `2.5D` Studio UI and `blank_woman*_25d` clay puppets while keeping NSFW Peach packs, adapting all `90` poses — everyday/roles/expressive/`28` Peach — and outfits/dresses directly onto Three.js 3D rigs, and replacing `2.5D` mode with **`🎬 Scene Stage`** inside `puppet-3d-mannequin.js` with live 3D Backdrops, Lighting Moods, movable 3D Scene Assets, 0-reload `3D Studio ↔ Scene Stage` toggle, and `_scenePropTexCache` GPU texture reuse; Munnin `100.0`, live `:8820` Chrome verified) alongside `eve v1.200.0` (proactive background WIP failure recovery: `420s` RunPod/media stall timeout, 1-shot transient auto-retry, lane-strict RunPod `Qwen3-32B-abliterated` / Gemini `3.8-flash` triage + failure escalation in `orchestrator_policy.py`, persistent chat + native OS failure alerts; `374 passed` pytest, `51 passed` Swift test, `856` SEIDR, Munnin `100.0`, rebuilt `/Applications/Eve.app`, synced Dispatch) on top of `v1.199.8`–`v1.199.10`.
3. **Ecosystem & Session Workflow Hygiene:** Operate on **1 Task = 1 Fresh Chat** anchored on Git-tracked `README_AI_HANDOFF.md` files, keeping WIP clean (finish/merge `Hovering` `v1.147.0` WIP cleanly when resuming `Hovering`).

## Active Uncommitted / In-Flight WIP Note
- **`Hovering` (`v1.0.8` -> `v1.147.0` spec WIP):** Has active uncommitted changes (`nemo-mascot` animated mascot & UI updates) — do not overwrite or reset without reviewing first.
- **`eitri`:** `.seidr/learning/EFFECTS.jsonl` has local telemetry delta (left unstaged).
