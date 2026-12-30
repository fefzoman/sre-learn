# Participant brief · 90 minutes · SIMULATED

You own the inventory report. A buyer reports seeing old stock shortly after a
release. Use [initial evidence](evidence.json) and the v1 delivery contract.
Don't read the controller source or solution before submitting. Ask a facilitator
for evidence; solo, use the prompts below without previewing later outputs.

| Minutes | Deliverable |
|---|---|
| 0–15 | Take command. Assign incident lead, investigator and scribe (rotate hats solo). State known impact, unknowns, and next update time. |
| 15–35 | Reconcile the expected 09:00 key from evidence. Draw two hypotheses and request one disconfirming observation each. Ask for the controller's baseline. |
| 35–55 | Freeze, hold or roll back with a specific rollback target. Justify which action you want tested first, then ask the controller for the result of that action. Draft a status update, not a notification. |
| 55–75 | Propose any second action. Reconcile again; verify the late repair and both new opportunities independently. Preserve the original result. |
| 75–90 | Submit UTC timeline, release decision, blameless review, named owners and two reproducible regression tests. |

Solo commands from the repository root: `python3 homelabs/incident/controller.py baseline`;
then select `reader` (restore reader), `rollback` (revert digest), or
`both` only after you have justified both actions. Each invocation resets to
the same inputs and simulates only your chosen actions. Save evidence in
local-evidence/; the controller writes nothing. No live changes.

Score 0–4 each for impact/key reconciliation, causal discrimination, reversible
action plus status, fresh verification plus retained miss, and owned/testable
review. Four requires concrete evidence, two a supported partial result, zero
absent. Target 16/20 with at least 3 each for mitigation and verification.
This independent tabletop score does not certify live cluster recovery.
