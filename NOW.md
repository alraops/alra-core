# NOW — Active Focus & Sprint Priorities

> **Updated:** `2026-12-26` · Keep this file short (read alongside `README_AI_HANDOFF.md` at the start of every new single-task chat).

## Top 3 Active Priorities
1. **Shipping & Distribution (`ALRA v5.0`):** Push real public outputs across `MOGGY` (slow-living content), `OYELO` (free audio news), and `PODIO` (women's sports audio-first) instead of unshipped private drafts.
2. **Production Studio Reliability (`eve v1.197.2` + `eitri v2.112.27` + `RunPod`):** Shipped `eitri v2.112.27` (Plan A Architectural Stabilization) dropping live `WebKit.WebContent` physical footprint from **`15.9 GB` peak / `16.16 GB` RSS -> `135.6 MB`** (`39.6 MB` WebKit Malloc, `53` GPU surfaces) and `WebKit.Networking` from **`2.3 GB` peak -> `9.6 MB`**: severed automatic background `off2d` WebGL sync across 2D stage/polls (`3D Pose` -> `Apply` stays on-demand), pooled offscreen `<canvas>` buffers (`_stageBufCanvasA/B`, `_thumbScratchCv`, `0×0` export cleanup), split `redrawCanvasOnly()` + `ResizeObserver` (`_bindSizeObs`) to stop Flexbox/Grid reflows, evicted `data:` URIs in `_imgCache` + preserved sprites across `runPoll()`, capped GLB buffers (`2`) without `buf.slice(0)` + serialized parses + full `WebGLRenderer.dispose()` on `close()`, and unmounted idle sibling iframes when `storyboard_stage` is visible (`58 passed` pytest, Munnin `100.0` / `0` findings, Huginn blessed `v2.112.27`, live `:8815/:8820` stress test passed with `0` freezes). Builds on `eitri v2.112.23–26` & `eve v1.197.2`.
3. **Ecosystem & Session Workflow Hygiene:** Operate on **1 Task = 1 Fresh Chat** anchored on Git-tracked `README_AI_HANDOFF.md` files, keeping WIP clean (finish/merge `Hovering` `v1.147.0` WIP cleanly when resuming `Hovering`).

## Active Uncommitted / In-Flight WIP Note
- **`Hovering` (`v1.0.8` -> `v1.147.0` spec WIP):** Has active uncommitted changes (`nemo-mascot` animated mascot & UI updates) — do not overwrite or reset without reviewing first.
- **`eitri`:** `.seidr/learning/EFFECTS.jsonl` has local telemetry delta (left unstaged).
