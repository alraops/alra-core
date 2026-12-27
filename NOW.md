# NOW — Active Focus & Sprint Priorities

> **Updated:** `2026-12-26` · Keep this file short (read alongside `README_AI_HANDOFF.md` at the start of every new single-task chat).

## Top 3 Active Priorities
1. **Shipping & Distribution (`ALRA v5.0`):** Push real public outputs across `MOGGY` (slow-living content), `OYELO` (free audio news), and `PODIO` (women's sports audio-first) instead of unshipped private drafts.
2. **Production Studio Reliability (`eve v1.197.2` + `eitri v2.112.25` + `RunPod`):** Shipped `eitri v2.112.25` eliminating `10.44 GB` of unbounded `storyboard_stage` poll/catalog receipts (`shared/slice_router.py` 30-file/`8 MB` ring buffer), stopping `34.36 GB` `WebKit.Networking` disk cache writes (`Cache-Control: no-store` in `studio_server.py`), fixing WebGL texture leaks in `_disposeObject3D` + capping custom `.glb` skin textures to `1024px`, adding a draggable/collapsible 3-tab floating 3D HUD with direct `±45°`/`±15°` character rotation & move buttons, preserving `Dots` across `UV Skin` switches, and baking `5` MPFB2 face presets (`regular`, `attractive`, `stunning`, `main_character`, `heroic`) across all `17` `.glb` archetypes (`56 passed` pytest, Munnin `100.0` / `0` findings, Huginn blessed `v2.112.25`, live `8820` browser verified). Builds on `eitri v2.112.23–24` & `eve v1.197.2`.
3. **Ecosystem & Session Workflow Hygiene:** Operate on **1 Task = 1 Fresh Chat** anchored on Git-tracked `README_AI_HANDOFF.md` files, keeping WIP clean (finish/merge `Hovering` `v1.147.0` WIP cleanly when resuming `Hovering`).

## Active Uncommitted / In-Flight WIP Note
- **`Hovering` (`v1.0.8` -> `v1.147.0` spec WIP):** Has active uncommitted changes (`nemo-mascot` animated mascot & UI updates) — do not overwrite or reset without reviewing first.
- **`eitri`:** `.seidr/learning/EFFECTS.jsonl` has local telemetry delta (left unstaged).
