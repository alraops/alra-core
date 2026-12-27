# NOW — Active Focus & Sprint Priorities

> **Updated:** `2026-12-26` · Keep this file short (read alongside `README_AI_HANDOFF.md` at the start of every new single-task chat).

## Top 3 Active Priorities
1. **Shipping & Distribution (`ALRA v5.0`):** Push real public outputs across `MOGGY` (slow-living content), `OYELO` (free audio news), and `PODIO` (women's sports audio-first) instead of unshipped private drafts.
2. **Production Studio Reliability (`eve v1.197.2` + `eitri v2.112.23` + `RunPod`):** Updated `eve v1.197.2` to full Eitri Storyboard Stage `:8820` parity (`17` `.glb` archetypes incl. `child_girl`/`child_boy`/`woman_elderly`/`man_elderly`, nationalities/ethnicities, all `20` `SCENARIO_PRESETS`, per-character role splitting such as basketball player + spectator without false duo romance poses, and expanded `eve_cast_manage(op='generate_3d')` Blender controls; `342 passed` pytest, `855` SEIDR checks, Munnin `100.0` / `0` findings, Huginn blessed `v1.197.2`). Builds on `eitri v2.112.23` RAM reduction (`~781 MB -> ~455 MB` RSS, `-41.8%`; `storyboard_live.json` `14.23 MB -> 562 KB`, `-96.1%`). Next: address Storyboard Stage visual/layout declutter if desired.
3. **Ecosystem & Session Workflow Hygiene:** Operate on **1 Task = 1 Fresh Chat** anchored on Git-tracked `README_AI_HANDOFF.md` files, keeping WIP clean (finish/merge `Hovering` `v1.147.0` WIP cleanly when resuming `Hovering`).

## Active Uncommitted / In-Flight WIP Note
- **`Hovering` (`v1.0.8` -> `v1.147.0` spec WIP):** Has active uncommitted changes (`nemo-mascot` animated mascot & UI updates) — do not overwrite or reset without reviewing first.
- **`eitri`:** `.seidr/learning/EFFECTS.jsonl` has local telemetry delta (left unstaged).
