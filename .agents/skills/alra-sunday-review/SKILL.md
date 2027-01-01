---
name: alra-sunday-review
description: >-
  15-minute Sunday Pacing & Distribution Review for ALRA OS v5.0. Pulls 7-Desk pacing metrics from
  Eve's progress.db, checks Created vs. Shipped Publicly, inspects RunPod budget, and audits
  uncommitted repo WIP across /Users/Main/projects/Advanced Vibe Coding/.
---

# ALRA Sunday 15-Minute Review (`v5.0`)

Run this workflow weekly (or whenever checking portfolio health across `ALRA LLC`).

## Steps
1. **Audit Repo & Ledger Health:**
   - Run `python3 "/Users/Main/projects/Advanced Vibe Coding/ALRA-core/.agents/workflows/ecosystem_audit.py"` (or execute it via Antigravity `run_workflow`) to inspect dirty Git trees, `README_AI_HANDOFF.md` coverage, `.agents/` parity, and `~/.eve/runpod_media.json` spend vs. the `$15.00` cap.
2. **Pull Live 7-Desk Pacing from Eve (`agy-eve-bridge`):**
   - Call `eve_tool_call` with `eve_progress_query` and `eve_activity_recap` (plus `eve_gateway_status`) to inspect:
     - **Donut Allocation (`hrs`):** Actual hours vs. targets (`LOPTR 10h`, `OYELO 4h`, `Campeona 4h`, `MOGGY 4h`, `EVE 4h`, `FRIDAY 6h`).
     - **Created vs. Shipped Publicly:** Identify drafts trapped on disk that need a public push.
     - **Readiness (`FRIDAY`):** Health, rest, and edge-learning consistency.
3. **Update `ALRA-core/NOW.md`:**
   - Keep `NOW.md` capped at Top 3 priorities + current uncommitted WIP notes, then commit cleanly in `ALRA-core/`.
