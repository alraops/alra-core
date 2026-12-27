# NOW — Active Focus & Sprint Priorities

> **Updated:** `2026-12-26` · Keep this file short (read alongside `README_AI_HANDOFF.md` at the start of every new single-task chat).

## Top 3 Active Priorities
1. **Shipping & Distribution (`ALRA v5.0`):** Push real public outputs across `MOGGY` (slow-living content), `OYELO` (free audio news), and `PODIO` (women's sports audio-first) instead of unshipped private drafts.
2. **Production Studio Reliability (`eve v1.197.2` + `eitri v2.112.26` + `RunPod`):** Shipped `eitri v2.112.26` eliminating `:8820` `Storyboard Stage` watchdog freezes & `WebKit.WebContent` Malloc/rAF cascades (`2.48 GB` -> `537.4 MB` physical footprint / `0%` idle CPU): throttled `scheduleAsyncImageRefresh` to active-shot deck thumbnails, passed `{ isDeckThumb: true }` so `animatronic-stage.js` never fires `syncStamp2dFrom3d` for deck thumbs, blocked competing `off2d` captures & 2D `H.redraw` storms while `3D Pose` is open (`live2dCache` raised to `24` + coalesced queue redraws), added `_glbFailSet` negative `404` caching + `MAX_GLB_BUF_BYTES` (`10 MB`) in `glb-rig-loader.js`, and gated `ui/studio.js` `renderLoop` on `window.__eitri_SANDBOX_VISIBLE__ !== false` (`57 passed` pytest, Munnin `100.0` / `0` findings, Huginn blessed `v2.112.26`, live `:8815/:8820` browser verified with `0` freezes). Builds on `eitri v2.112.23–25` & `eve v1.197.2`.
3. **Ecosystem & Session Workflow Hygiene:** Operate on **1 Task = 1 Fresh Chat** anchored on Git-tracked `README_AI_HANDOFF.md` files, keeping WIP clean (finish/merge `Hovering` `v1.147.0` WIP cleanly when resuming `Hovering`).

## Active Uncommitted / In-Flight WIP Note
- **`Hovering` (`v1.0.8` -> `v1.147.0` spec WIP):** Has active uncommitted changes (`nemo-mascot` animated mascot & UI updates) — do not overwrite or reset without reviewing first.
- **`eitri`:** `.seidr/learning/EFFECTS.jsonl` has local telemetry delta (left unstaged).
