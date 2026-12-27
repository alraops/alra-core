# NOW — Active Focus & Sprint Priorities

> **Updated:** `2026-12-26` · Keep this file short (read alongside `README_AI_HANDOFF.md` at the start of every new single-task chat).

## Top 3 Active Priorities
1. **Shipping & Distribution (`ALRA v5.0`):** Push real public outputs across `MOGGY` (slow-living content), `OYELO` (free audio news), and `PODIO` (women's sports audio-first) instead of unshipped private drafts.
2. **Production Studio Reliability (`eve v1.197.2` + `eitri v2.112.22` + `RunPod`):** Eliminated persistent `8820` `Isolated Freeze Contained` kickouts when opening `3D Pose` & rotating actors (removed self-rearming `wakeRender` inside `syncRigOverlayVisuals`, switched live `WebGLRenderer` off `preserveDrawingBuffer: true`, added `_disposeObject3D` GPU cleanup & dirty-gated overlay/gyro redraws, ignored hidden keepalive cells & raised `storyboard_stage` watchdog timeout to `12s` in `host.js?v=73`, fixed `slice.js` `ReferenceError` + `sbScheduleSave` no-op + `glb-rig-loader.js?v=13` inflight error leak; `53 passed` pytest, Munnin `100.0` / `0` findings, Huginn blessed `v2.112.22`, live 360° orbit + `8s` watchdog stress test passed). Building on `v2.112.21` (46 MPFB2 packs: `374` outfits/shoes/accessories, `45` hairstyles, `78` skins, `100` poses, `59ms` model catalog). Next: sync `eve` to Dispatch when ready, or execute Storyboard Stage UX declutter/simplification plan once approved.
3. **Ecosystem & Session Workflow Hygiene:** Operate on **1 Task = 1 Fresh Chat** anchored on Git-tracked `README_AI_HANDOFF.md` files, keeping WIP clean (finish/merge `Hovering` `v1.147.0` WIP cleanly when resuming `Hovering`).

## Active Uncommitted / In-Flight WIP Note
- **`Hovering` (`v1.0.8` -> `v1.147.0` spec WIP):** Has active uncommitted changes (`nemo-mascot` animated mascot & UI updates) — do not overwrite or reset without reviewing first.
- **`eitri`:** `.seidr/learning/EFFECTS.jsonl` has local telemetry delta (left unstaged).
