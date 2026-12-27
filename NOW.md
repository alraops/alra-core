# NOW — Active Focus & Sprint Priorities

> **Updated:** `2026-12-26` · Keep this file short (read alongside `README_AI_HANDOFF.md` at the start of every new single-task chat).

## Top 3 Active Priorities
1. **Shipping & Distribution (`ALRA v5.0`):** Push real public outputs across `MOGGY` (slow-living content), `OYELO` (free audio news), and `PODIO` (women's sports audio-first) instead of unshipped private drafts.
2. **Production Studio Reliability (`eve v1.197.2` + `eitri v2.112.1` + `RunPod`):** Shipped MPFB2 System Asset Packs (eyes, lashes, brows, hair, skins, clothes) on `/Volumes/Extreme SSD/ALRA Studio/mpfb_user_data/`, headless Blender character builder & morph baker (`storyboard.generate_blender_character` + air-gapped MakeHuman UV skins & `EXPLICIT_UV_SKINS`), interactive Blender-style corner XYZ orientation gyroscope (`#sb3dAxisGyro`), whole-character `✥ Move XYZ` 3D arrows + X/Y/Z meters sliders, cross-mode `+ Woman`/`+ Man`/`+ Bare` spawning inside `3D Pose` bidirectionally synced with Stage Mode, sex-filtered live UV texture swapping (`glb-rig-loader.js` `tex.flipY = false`), lazy 16-slot LRU pose-indexed 2.5D loader, and `expand_360_packs.py` 14-character turnaround batch expansion (`53` eitri + `10` eve tests passing, Munnin `0` findings, Huginn blessed `v2.112.1`, live WebGL + 2D Stage browser verified). Next: sync `eve` to Dispatch when ready and verify finished `expand_360_packs.py` 936-cutout batch completion.
3. **Ecosystem & Session Workflow Hygiene:** Operate on **1 Task = 1 Fresh Chat** anchored on Git-tracked `README_AI_HANDOFF.md` files, keeping WIP clean (finish/merge `Hovering` `v1.147.0` WIP cleanly when resuming `Hovering`).

## Active Uncommitted / In-Flight WIP Note
- **`Hovering` (`v1.0.8` -> `v1.147.0` spec WIP):** Has active uncommitted changes (`nemo-mascot` animated mascot & UI updates) — do not overwrite or reset without reviewing first.
- **`eitri`:** `.seidr/learning/EFFECTS.jsonl` has local telemetry delta (left unstaged).
