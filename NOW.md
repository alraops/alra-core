# NOW — Active Focus & Sprint Priorities

> **Updated:** `2026-12-27` · Keep this file short (read alongside `README_AI_HANDOFF.md` at the start of every new single-task chat).

## Top 3 Active Priorities
1. **Shipping & Distribution (`ALRA v5.0`):** Push real public outputs across `MOGGY` (slow-living content), `OYELO` (free audio news), and `PODIO` (women's sports audio-first) instead of unshipped private drafts.
2. **Production Studio Reliability (`eve v1.197.3` + `eitri v2.112.29` + `RunPod`):** Shipped `eve v1.197.3` syncing `eitri v2.112.24`–`v2.112.29` parity (`face_preset`, `rot_3d_x/y/z`, `17` role & intimate `pose_3d` presets with distinct male-receiver vs. female-giver framing, Full-Viewport `3D Pose` / Plan A workflow knowledge) AND adding Dispatch-to-Main SSH `:8815` relay (`slices/eitri_bridge/main_relay.py`) so Eve controls `/Applications/eitri.app` live from Dispatch (`344 passed` pytest, `855` SEIDR checks, Munnin `100.0`, Huginn blessed, live `:8815` verified). Builds directly on `eitri v2.112.29` Full-Viewport `3D Pose` + `v2.112.27` Plan A Stabilization (`15.9 GB -> 135.6 MB` `WebKit.WebContent`).
3. **Ecosystem & Session Workflow Hygiene:** Operate on **1 Task = 1 Fresh Chat** anchored on Git-tracked `README_AI_HANDOFF.md` files, keeping WIP clean (finish/merge `Hovering` `v1.147.0` WIP cleanly when resuming `Hovering`).

## Active Uncommitted / In-Flight WIP Note
- **`Hovering` (`v1.0.8` -> `v1.147.0` spec WIP):** Has active uncommitted changes (`nemo-mascot` animated mascot & UI updates) — do not overwrite or reset without reviewing first.
- **`eitri`:** `.seidr/learning/EFFECTS.jsonl` has local telemetry delta (left unstaged).
