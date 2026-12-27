# NOW — Active Focus & Sprint Priorities

> **Updated:** `2026-12-26` · Keep this file short (read alongside `README_AI_HANDOFF.md` at the start of every new single-task chat).

## Top 3 Active Priorities
1. **Shipping & Distribution (`ALRA v5.0`):** Push real public outputs across `MOGGY` (slow-living content), `OYELO` (free audio news), and `PODIO` (women's sports audio-first) instead of unshipped private drafts.
2. **Production Studio Reliability (`eve v1.197.2` + `eitri v2.112.23` + `RunPod`):** Cut idle `eitri.app` + server + WebKit RAM from **`~781 MB` -> `~455 MB`** (`-41.8%`) and shrunk `~/.eitri/live_stage/storyboard_live.json` from **`14.23 MB` -> `562 KB` (`-96.1%`)** by externalizing inline base64 PNGs to `/api/media?path=...` files (`live_stage/assets/`), deduplicating undo blobs (`MAX_SB_HISTORY = 15`), capping Paint (`4` shots LRU) + GLB (`4`) + UV (`8`) + Soften (`4`) + Hair (`6`) + SkinWash (`8`) caches, pruning `-611` dead lines in `paint-tools.js` (`745` lines), disposing idle `off2d` WebGL context, gating hidden/2500ms polling, and lazy-loading `scipy`/`numpy` out of `studio_server.py` boot (`438 MB -> 133 MB`; `66 passed` pytest, Munnin `100.0` / `0` findings, Huginn blessed `v2.112.23`, live `8820` browser verified). Builds directly on `v2.112.22` (`8820` `3D Pose` rotation freeze fix). Next: sync `eve` to Dispatch when ready, or address Storyboard Stage visual/layout declutter if desired.
3. **Ecosystem & Session Workflow Hygiene:** Operate on **1 Task = 1 Fresh Chat** anchored on Git-tracked `README_AI_HANDOFF.md` files, keeping WIP clean (finish/merge `Hovering` `v1.147.0` WIP cleanly when resuming `Hovering`).

## Active Uncommitted / In-Flight WIP Note
- **`Hovering` (`v1.0.8` -> `v1.147.0` spec WIP):** Has active uncommitted changes (`nemo-mascot` animated mascot & UI updates) — do not overwrite or reset without reviewing first.
- **`eitri`:** `.seidr/learning/EFFECTS.jsonl` has local telemetry delta (left unstaged).
